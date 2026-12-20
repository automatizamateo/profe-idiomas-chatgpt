# 03 · REVISAR Y CORREGIR LAS CLASES

Lee antes `prompts/00_PLAN_GENERAL.md`, `CONFIG.md` y `plantillas/FORMATO_CLASE.md`.

**Objetivo:** que ninguna clase enseñe algo falso. Hazlo con ojos que no hayan escrito las clases. Si puedes usar subagentes, encarga la revisión a otros, **sin darles tus conclusiones**: solo las clases y la fuente de verdad (`extraido/`).

## 1. Muestreo

Elige al azar unas 12 clases repartidas por todo el curso, con al menos 2 repasos. En cada una, compara con `extraido/unidades/`:

- cada ejemplo «del libro» y cada respuesta sin «(extra)»: ¿está en el libro y la traducción es correcta?
- la regla de «Explicación»: ¿coincide con lo que dice el libro?
- los ítems «(extra)» y las frases modelo: ¿son correctos y naturales en {VARIANTE}?

**Si aparece más de un error grave, revisa todas las clases** (punto 2).

## 2. Revisión completa

Repartid las clases por bloques, uno por revisor. Cada revisor corrige **en el propio archivo**, con cambios mínimos, buscando estos fallos, que son los que más aparecen:

1. **Reglas simplificadas que contradicen al libro.** Por ejemplo, decir que solo vale una construcción cuando el libro da dos, y marcar como error la otra.
2. **Pronunciación mal descrita para {VARIANTE}.** Cada descripción de sonido se comprueba.
3. **Frases modelo o ítems (extra) poco naturales**, o que no tienen sentido.
4. **Ejemplos «del libro» alterados** sin necesidad. Actualizar la ortografía sí es correcto.
5. **Ítems que no se entienden dichos en voz alta**: fragmentos sin sujeto, huecos ambiguos, respuestas que no son las únicas correctas sin decirlo.
6. **«Errores típicos» que no son errores reales.**
7. **Errores del idioma:** concordancia, régimen, modo verbal, orden de los pronombres, vocabulario de otra variante.
8. **Traducciones incorrectas.**

No cambies los códigos, las cabeceras, la estructura ni el número de ítems. Si dudas de si algo es un error, no lo toques y anótalo.

## 3. Cierre

Ejecuta `python3 scripts/ensamblar.py && python3 scripts/verificar.py` (debe decir «Todo correcto»). Termina con:
- el número de correcciones por unidad;
- las dudas que no se tocaron;
- una frase sobre lo que **no** se ha podido comprobar: el comportamiento real en ChatGPT, que es la prueba de humo de `docs/INSTALAR_EN_CHATGPT.md`.
