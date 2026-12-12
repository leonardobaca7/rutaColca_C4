"""Compuertas de calidad para código asistido por IA.
Uso: python calidad/verificar.py rutacolca.reembolso
"""
import ast
import json
import os
import pathlib
import re
import subprocess
import sys
import tempfile

RAIZ = pathlib.Path(__file__).resolve().parents[1]
APROBADAS = {
    l.strip()
    for l in (RAIZ / "calidad/dependencias_aprobadas.txt").read_text(encoding="utf-8").splitlines()
    if l.strip() and not l.startswith("#")
}


def correr(cmd, **kw):
    try:
        return subprocess.run(
            cmd, cwd=RAIZ, capture_output=True, encoding="utf-8", errors="replace", **kw
        )
    except OSError as error:
        raise SystemExit(f"No se pudo ejecutar la herramienta {cmd[0]}: {error}") from error


def main(modulo):
    archivo = RAIZ / (modulo.replace(".", "/") + ".py")
    entorno = {**os.environ, "MODULO": modulo, "PYTHONUTF8": "1"}
    resultados = []

    def compuerta(nombre, ok, detalle):
        resultados.append(ok)
        print(f"{'PASA ' if ok else 'FALLA'} {nombre:<24} {detalle}")

    with tempfile.TemporaryDirectory(prefix="rutacolca-cobertura-") as directorio:
        cov_file = pathlib.Path(directorio) / "cov.json"
        r = correr(
            [
                sys.executable,
                "-m",
                "pytest",
                "-q",
                "-p",
                "no:cacheprovider",
                "tests",
                f"--cov={modulo}",
                f"--cov-report=json:{cov_file}",
            ],
            env={**entorno, "COVERAGE_FILE": str(cov_file.with_name(".coverage"))},
        )
        try:
            cov = json.loads(cov_file.read_text(encoding="utf-8"))["totals"]["percent_covered"]
        except (OSError, ValueError, KeyError):
            cov = None
    linea = r.stdout.strip().splitlines()[-1] if r.stdout.strip() else r.stderr[-200:]
    compuerta("1. Pruebas de la spec", r.returncode == 0, linea)

    compuerta(
        "2. Cobertura >= 90 %",
        cov is not None and cov >= 90,
        f"{cov:.0f} %" if cov is not None else "sin informe de cobertura válido",
    )

    r = correr(["ruff", "check", "--select", "E,F,B,S", "--output-format", "concise", str(archivo)])
    avisos = [l.split(": ", 1)[1].split()[0] for l in r.stdout.splitlines() if ".py:" in l]
    compuerta(
        "3. Estilo y errores",
        r.returncode == 0,
        ", ".join(avisos) or (r.stderr.strip() if r.returncode else "sin avisos"),
    )

    r = correr(["bandit", "-q", "-f", "json", str(archivo)])
    try:
        reporte_bandit = json.loads(r.stdout)
        altos = [
            i["test_id"]
            for i in reporte_bandit["results"]
            if i["issue_severity"] in ("MEDIUM", "HIGH")
        ]
        bandit_valido = r.returncode in (0, 1) and not reporte_bandit["errors"]
    except (ValueError, KeyError, TypeError):
        altos, bandit_valido = [], False
    compuerta(
        "4. Seguridad (bandit)",
        bandit_valido and not altos,
        (", ".join(sorted(set(altos))) or "sin hallazgos medios o altos")
        if bandit_valido else "análisis incompleto o informe inválido",
    )

    r = correr(["radon", "cc", "-j", str(archivo)])
    try:
        bloques_radon = json.loads(r.stdout)
        cc = max(
            (b["complexity"] for bloques in bloques_radon.values() for b in bloques),
            default=0,
        )
    except (ValueError, AttributeError, KeyError, TypeError):
        cc = None
    radon_valido = r.returncode == 0 and cc is not None
    compuerta(
        "5. Complejidad <= 10",
        radon_valido and cc <= 10,
        f"máxima {cc}" if radon_valido else "análisis incompleto o informe inválido",
    )

    imports = {
        (n.module if isinstance(n, ast.ImportFrom) else a.name).split(".")[0]
        for n in ast.walk(ast.parse(archivo.read_text(encoding="utf-8")))
        if isinstance(n, (ast.Import, ast.ImportFrom))
        for a in (n.names if isinstance(n, ast.Import) else [n])
        if (n.module if isinstance(n, ast.ImportFrom) else a.name) is not None
    }
    ajenas = sorted(
        i
        for i in imports
        if i not in sys.stdlib_module_names and i not in APROBADAS and i != "rutacolca"
    )
    compuerta(
        "6. Dependencias aprobadas",
        not ajenas,
        ", ".join(ajenas) or "solo stdlib, aprobadas o internas",
    )

    texto = archivo.read_text(encoding="utf-8")
    duplica = "LIMITE_AGENTE" not in texto or re.search(r"\b(300|500)\b", texto)
    compuerta(
        "7. Regla de la política",
        not duplica,
        "usa politica.LIMITE_AGENTE" if not duplica else "límite escrito a mano",
    )

    print(f"\nResultado: {sum(resultados)}/{len(resultados)} compuertas")
    sys.exit(0 if all(resultados) else 1)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "rutacolca.reembolso")
