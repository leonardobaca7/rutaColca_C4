"""Calcula kappa de Cohen con ponderación cuadrática para notas de 1 a 5."""
import argparse
import json
from collections import Counter
from itertools import combinations
from pathlib import Path


def nota_valida(nota):
    return type(nota) is int and 1 <= nota <= 5


def notas_disponibles(items, nombre):
    return sum(nota_valida(item.get(nombre)) for item in items)


def kappa_ponderada(a, b):
    if len(a) != len(b) or not a or not all(nota_valida(n) for n in [*a, *b]):
        raise ValueError("se requieren dos listas del mismo tamaño con notas de 1 a 5")
    total = len(a)
    observado = sum((x - y) ** 2 for x, y in zip(a, b))
    esperado = sum((x - y) ** 2 * fx * fy for x, fx in Counter(a).items()
                   for y, fy in Counter(b).items())
    return 1 - total * observado / esperado if esperado else None


def informar(items, evaluadores):
    if not items or len({i["id"] for i in items}) != len(items):
        raise ValueError("se requiere una lista no vacía con identificadores únicos")
    total = len(items)
    disponibles = {nombre: notas_disponibles(items, nombre) for nombre in evaluadores}
    for nombre, cantidad in disponibles.items():
        print(f"{nombre}: {cantidad}/{total} notas")
    completos = [nombre for nombre, cantidad in disponibles.items() if cantidad == total]
    if len(completos) < 2:
        print("Kappa pendiente: faltan dos evaluaciones completas y comparables.")
    for a, b in combinations(completos, 2):
        kappa = kappa_ponderada([i[a] for i in items], [i[b] for i in items])
        mayor = max(abs(i[a] - i[b]) for i in items)
        ids = ", ".join(i["id"] for i in items if abs(i[a] - i[b]) == mayor)
        valor = f"{kappa:.3f}" if kappa is not None else "indefinida"
        print(f"kappa({a}, {b}) = {valor}. Diferencia máxima: {mayor} ({ids}).")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("juicios", nargs="?", type=Path, default=Path("juicios.json"))
    args = parser.parse_args()
    datos = json.loads(args.juicios.read_text(encoding="utf-8-sig"))
    items = datos["items"]
    columnas = ["juez", "juez_calibrado", "docente_A", "docente_B", "grupo"]
    informar(items, datos.get("evaluadores", columnas))


if __name__ == "__main__":
    main()

