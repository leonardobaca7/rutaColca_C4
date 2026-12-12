# AG-15 · Bitácora de IA y verificación

## Registro histórico del grupo

| Integrante | Rol documentado | Evidencia |
| --- | --- | --- |
| Emanuel Hilacondo Begazo | Analista de la especificación | E1, escenarios Gherkin. |
| German Arturo Chipana Jeronimo | Revisor del PR | E2, hoja de revisión y dictamen. |
| Leonardo Juan José Baca Calsin | Desarrollo y TDD | E3, implementación y pruebas. |
| Mauro Snayder Sullca Mamani | Compuertas, AGENTS.md y bitácora | E3–E5, verificador, workflow y documentación. |

La bitácora original, conservada en Git en `8907a90`, registra P1 y un prompt de implementación que pedía 15 pruebas, siete compuertas, redondeo decimal, política centralizada y ausencia de ejecución de shell. Según ese registro, las fases fueron **Roja**, ocho fallos del borrador en la suite independiente, **Verde**, 15 pruebas aprobadas en la primera propuesta, y **Refactor**, división de una línea larga observada por Ruff. La bitácora describe **una corrección** al asistente. En Git, la implementación y las pruebas se incorporaron juntas en `9f7d442`. La salida de esa primera propuesta y su tiempo de trabajo original no quedaron registrados por separado.

## Revisión P1 del 12 de diciembre de 2026

**Herramienta:** Codex (GPT-6). **Insumos:** HU-RC-21, el borrador docente, su suite, `AGENTS.md` y la hoja previa del grupo.

**Consigna aplicada**

> Actúa como revisor senior de Python en un equipo que usa TDD. Contrasta HU-RC-21 con el borrador docente y su suite. Lista cada defecto con archivo, línea, gravedad, riesgo y comprobación. Distingue los defectos del código y el de la suite. No reescribas el código ni ejecutes acciones externas.

**Respuesta registrada de Codex**

1. Borrador, 5–8, alto. La dependencia externa no figura en la lista aprobada. La carga opcional introduce un cambio de comportamiento según el entorno. Contrastar contra el catálogo del proyecto.
2. Borrador, 14, alto. Con exactamente 72 h aplica 50 %. Contrastar con el criterio inclusivo y la prueba del borde.
3. Borrador, 20, alto. El cálculo usa binario y el fallback redondea de forma incompatible con la mitad hacia arriba. Verificar el ejemplo de S/ 120,25 al 50 %.
4. Borrador, 21, alto. El umbral de S/ 500 omite casos que requieren aprobación. Verificar la política y un reembolso de S/ 350.
5. Borrador, 22–23, crítico. El dato de correo llega a un shell y la función añade envío de correo fuera del alcance. Revisar con análisis estático y eliminar el efecto de la implementación.
6. Borrador, 11–19, alto. Acepta montos, horas o motivos inválidos. Contrastar con las pruebas de `ValueError`.
7. Suite del borrador, 9–10, alto. La aserción de 72 h codifica 50 % como correcto. Cotejar su expectativa con la especificación.

**Cotejo:** 7 coincidencias, 0 omisiones y 0 hallazgos adicionales sin sustento en esta revisión. La hoja original asignaba mayor severidad a varios defectos. Se mantuvo la prioridad de la ejecución de shell, la dependencia y la política de supervisión. Codex conocía la hoja previa, por lo que el cotejo comprueba consistencia. El supuesto falso positivo histórico sobre `typing.Protocol` se conserva únicamente en el historial de Git, sin atribuirlo a la revisión actual.

## Sesión de cierre

| Actividad | Solicitud y verificación |
| --- | --- |
| Especificación y pruebas | Precisar el escenario inválido con S/ 0, 10 h y motivo cliente. Alinear las aserciones de monto, porcentaje y derivación con los seis escenarios y conservar las 15 pruebas independientes. |
| Comparación contra el borrador | Ejecutar las tres pruebas propias y la suite independiente. Confirmado: 3/3 propias, 7/15 independientes sobre el v0 y 15/15 en la implementación. |
| Compuertas y verificador | Reproducir 2/7 y 7/7 en local. Usar cobertura aislada por ejecución y rechazar análisis de herramientas que no pudieron completarse. |
| CI y documentación | Corregir la ruta del caché de pip con un archivo de versiones comprobadas. Preparar el PR de cierre, sincronizar el informe con el repositorio y conservar los artefactos del borrador. |

Tiempo observado para la corrección técnica y la verificación local del 12 de diciembre de 2026: aproximadamente 3 minutos, de 12:59 a 13:02 (hora peruana). El tiempo de la sesión histórica del grupo no está documentado. Las salidas incluyen los tiempos de pytest para cada corrida.

## Socialización

- Una suite que espera 50 % a las 72 h confirma una expectativa contraria a la historia de usuario. La aserción debe contrastarse con la especificación.
- G1 acusa el resultado del cálculo. La hoja de revisión identifica que la aserción de la suite del borrador está escrita con la expectativa equivocada.
- El 94 % de cobertura del v0 mide líneas ejecutadas. El umbral, el redondeo y la validación requieren comprobaciones específicas.
- Para evaluar productividad, registrar tiempo de implementación, revisión y retrabajo, correcciones al asistente y defectos posteriores a la revisión.
