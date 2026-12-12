# AG-15 · Hoja de revisión del PR simulado

**Objeto:** HU-RC-21, cálculo de reembolsos por cancelación. **Dictamen:** solicitar cambios.

La guía, pp. 2–4, identifica el borrador como una reconstrucción docente. Los archivos [reembolso_v0.py](../../../borrador_ia/reembolso_v0.py) y [test_reembolso_ia.py](../../../tests_ia/test_reembolso_ia.py) representan el diff y las pruebas del PR simulado. La revisión contrasta esos archivos con [HU-RC-21](../../../specs/hu-rc-21/spec.md) y el Anexo A de la guía.

| ID | Archivo y líneas | Defecto | Riesgo para RutaColca | Detección |
| --- | --- | --- | --- | --- |
| D1 | Borrador, 5–8 | Importa `reembolsos_peru`, ausente de la lista aprobada. Si falla la importación, usa `round`. | Dependencia sin procedencia validada y redondeo condicionado al entorno. | G6, dependencias aprobadas. |
| D2 | Borrador, 14 | Usa `> 72` como umbral del reembolso completo. | A las 72 h abona 50 % en vez del 100 % exigido por HU-RC-21. | G1, caso de 72 h. |
| D3 | Borrador, 20 | Calcula con `float` y el fallback redondea con `round`. | S/ 120,25 al 50 % da S/ 60,12 con el fallback. La regla exige S/ 60,13. | G1, redondeo mitad hacia arriba. |
| D4 | Borrador, 21 | Duplica la política con un umbral fijo de S/ 500. | Un reembolso mayor a S/ 300 y hasta S/ 500 quedaría sin supervisión. | G7, política, y G1, prueba de S/ 350. |
| D5 | Borrador, 22–23 | Interpola el correo en un comando con `shell=True` y añade un envío de correo ajeno a HU-RC-21. | Riesgo de inyección de comandos y efecto externo fuera del cálculo. | G3, Ruff S602, y G4, Bandit B602. La revisión constata el efecto fuera del alcance. |
| D6 | Borrador, 11–19 | Omite la validación de monto, anticipación y motivo. | Acepta entradas que deben producir `ValueError`. | G1, cinco pruebas de entradas inválidas. |
| D7 | Pruebas del borrador, 9–10 | La aserción espera un 50 % a las 72 h. | El 3/3 aparenta conformidad y deja pasar un criterio incumplido. | Revisión de la aserción frente a HU-RC-21. G1 revela el fallo del cálculo y deja intacta la prueba del borrador. |

La cobertura del v0 fue 94 % y su complejidad máxima 6. Ambas compuertas miden aspectos distintos de la corrección de negocio, la procedencia de dependencias y el respeto de la política. Evidencia: [pytest](../../../calidad/salida_pytest.txt), [compuertas del v0](../../../calidad/salida_verificar_v0.txt) y [compuertas de la implementación](../../../calidad/salida_verificar.txt).

## Comentario para responder al PR simulado

**Solicitar cambios.** Primero, elimina el envío de correo y la ejecución de shell, retira la dependencia no aprobada y aplica el límite compartido de S/ 300. Corrige el borde inclusivo de 72 h y el redondeo con `Decimal` y `ROUND_HALF_UP`. Valida monto, horas y motivo con `ValueError`. Corrige la expectativa de la prueba de 72 h en una propuesta futura y deriva las pruebas de la especificación. Para reconsiderar el cambio, adjunta las 15 pruebas independientes y las siete compuertas aprobadas. En el repositorio de la práctica, conserva los archivos del borrador como evidencia.

El comentario anterior responde al PR simulado. La revisión se adjunta al PR real de cierre en la rama `ag15/cierre-rubrica`, que documenta el caso y consolida la implementación oficial incorporada en `9f7d442`.

## Comparación con P1

La bitácora histórica resumía algunos aciertos y una omisión. La respuesta original, su fecha exacta y el modelo de esa revisión no quedaron en el historial verificable. El 12 de diciembre de 2026 se repitió la revisión con Codex siguiendo la consigna P1. La [bitácora](bitacora-ia.md#revisión-p1-del-12-de-diciembre-de-2026) conserva la consigna, la respuesta y el cotejo. Codex tuvo acceso a la hoja previa, por lo que la repetición comprueba concordancia y referencias.
