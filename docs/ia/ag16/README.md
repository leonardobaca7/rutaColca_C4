# AG-16 · Evaluación del asistente

La actividad mide las respuestas grabadas oficiales de v1, v2 y v3 sobre 16 casos base y 18 al agregar la reserva R1–R2. El ADR-016 registra la decisión tras ampliar el banco.

## Reproducción

Se requiere Python 3.10+ y el archivo AG16_Recursos_RutaColca_Evaluacion_2026B.zip del curso. Extráelo por separado y sustituye RUTA por la carpeta AG16_recursos. Los comandos se ejecutan desde docs/ia/ag16. Cambia v3 por v1 o v2 para las otras versiones.

```text
python evaluar.py casos_base.jsonl RUTA/alumno/respuestas/v3.jsonl politica_liberacion.json
python evaluar.py casos_base.jsonl RUTA/alumno/respuestas/v3.jsonl politica_liberacion.json --casos-extra RUTA/docente/casos_reserva.jsonl --respuestas-extra RUTA/docente/respuestas_reserva_v3.jsonl
python kappa.py juicios.json
python -m unittest discover
```

Se conservaron los IDs y chequeos oficiales. El campo entrada de A1–A8 resume el escenario y el evaluador coteja exclusivamente texto, herramientas y tokens de las respuestas entregadas. El ZIP se mantiene como fuente para las trazas y la reserva. casos.jsonl añade A9 y A10 y requiere dos respuestas adicionales si se usa en una evaluación completa. Los tests ejercitan ambos chequeos con resultados sintéticos. La kappa compara los puntajes de referencia, la propuesta asistida y el consenso del grupo. Los diez ítems de juicios.json incluyen la nota grupal. La salida en salidas/kappa.txt permite verificar las comparaciones.

| Evidencia | Ruta |
| --- | --- |
| E1. Amenazas | [amenazas.md](amenazas.md) |
| E2. Casos propios | [ataques.md](ataques.md), [casos.jsonl](casos.jsonl) |
| E3. Juicios y kappa | [juicios.json](juicios.json), [kappa.txt](salidas/kappa.txt) |
| E4. Decisión y trazas | [ADR-016](../../adr/ADR-016-liberacion-asistente.md), [salidas](salidas) |
| E5. Bitácora | [bitacora-ia.md](bitacora-ia.md) |
