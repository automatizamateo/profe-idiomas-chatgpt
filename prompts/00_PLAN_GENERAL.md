# 00 · PLAN GENERAL (léelo antes de cualquier otro prompt)

Eres un agente con acceso a los archivos de esta carpeta. Vas a convertir un libro de texto de idiomas en un profesor particular para un **Proyecto de ChatGPT** (plan gratuito, usado sobre todo por **voz**). Los datos del curso están en `CONFIG.md`: léelo ahora. En estos prompts, `{VARIANTE}`, `{LENGUA_DEL_ALUMNO}` y demás marcadores entre llaves son los valores de `CONFIG.md`.

## Qué se construye

- **Instrucciones del proyecto**, en versión completa y mini, a partir de `plantillas/`.
- **Exactamente 5 archivos**, que es el máximo del plan gratis:
  1. `1_GUIA_DEL_PROFESOR.md`: mapa del curso, método, memoria y casos.
  2. `2_CLASES_…`, `3_CLASES_…` y `4_CLASES_…`: las clases, repartidas por unidades.
  3. `5_CUADERNO.md`: la ficha del alumno, de 25 líneas como máximo.
- El usuario los instala siguiendo `docs/INSTALAR_EN_CHATGPT.md`. Tú no tocas ChatGPT.

## Flujo y carpetas

| Paso | Prompt | Entrada | Salida |
|---|---|---|---|
| 1 | `01_EXTRAER_UNIDADES.md` | `extraido/paginas/pNNN.txt` + el libro en `libro/` | `extraido/temario.md`, `extraido/unidades/unidad_NN.md`, opcional `extraido/apendice.md` |
| 2 | `02_ESCRIBIR_CLASES.md` | `extraido/` | `clases/clases_UNN.md` (uno por unidad), opcional `clases/EXTRA_GUIA.md` |
| 3 | `03_REVISAR_CLASES.md` | `clases/` + `extraido/` | `clases/` corregido |
| 4 | `python3 scripts/ensamblar.py` y `python3 scripts/verificar.py` | `clases/`, `plantillas/`, `CONFIG.md` | `salida/` |

## Reglas que valen para todo

1. **No inventes contenido del libro.** Lo que se presenta como «del libro» tiene que estar en el libro. El material nuevo de práctica se permite si va marcado «(extra)».
2. **Lo ilegible no se usa.** Si el texto extraído no se lee bien en un punto importante (una regla, una tabla), mira la imagen de la página (ver `01`). Si sigue sin leerse, déjalo fuera.
3. **Variante fija:** todo el idioma que se aprende va en la variante de `CONFIG.md` (VARIANTE y REGLAS_DE_VARIANTE): ortografía, vocabulario, gramática y descripciones de pronunciación. Si el libro usa una ortografía antigua, actualízala y avisa en `clases/EXTRA_GUIA.md`.
4. **Para el oído:** las clases se van a decir en voz alta. Nada de tablas ni símbolos en las explicaciones.
5. **Clases cortas:** 10-15 minutos con el cierre incluido. Un solo punto de gramática por clase.
6. **Paraleliza:** si tu entorno permite subagentes, reparte el trabajo por grupos de 2-3 unidades. Dale a cada uno este plan, el prompt del paso y, en el paso 2, una clase ya escrita por ti como modelo de estilo.
7. **Copyright:** el libro, `extraido/`, `clases/` y `salida/` no se publican nunca. Ya están en `.gitignore`. No los subas a ningún sitio.
8. **Informa con honestidad:** al terminar cada paso, di qué se hizo, qué quedó fuera y qué no se pudo comprobar.

## Antes de empezar, pregunta al usuario

Pregúntalo todo junto, y sigue con los valores de `CONFIG.md` si no contesta:
- ¿Están bien los datos de `CONFIG.md`?
- ¿El alumno ha hecho los niveles anteriores del libro?
- ¿Cómo quiere que el profesor llame al alumno? Se escribe en el cuaderno, `salida/archivos/5_CUADERNO.md`, después de ensamblar.
