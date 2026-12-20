# 01 · EXTRAER LAS UNIDADES DEL LIBRO

Lee antes `prompts/00_PLAN_GENERAL.md` y `CONFIG.md`.

**Objetivo:** convertir el texto bruto del libro (`extraido/paginas/pNNN.txt`, creado por `scripts/extraer_texto.sh`) en **una ficha limpia y fiel por unidad**. Esas fichas son la fuente de verdad para todo lo que viene después. **Aquí solo se extrae.** Todavía no se escriben clases.

## 1. Mapa del libro

1. Busca el índice (las primeras páginas) y localiza dónde empieza cada unidad. Suele haber una página de apertura con un título como «Unidade 3» o «Unit 3», o una cabecera repetida.
2. Calcula el **desfase** entre la página del archivo y la página impresa: busca un número de página impreso en el texto y compáralo con el número de archivo.
3. Localiza los apéndices: gramática, conjugaciones, ejercicios de repaso o consolidación, soluciones y glosario.
4. Escribe ese mapa al principio de `extraido/temario.md` y **compruébalo**: abre la primera página de cada unidad. Es fácil confundir el número de unidades.

## 2. Temario

En `extraido/temario.md`, por cada unidad: título, temas, gramática, vocabulario, fonética y funciones comunicativas, tal como las da el índice del libro. Añade una nota breve sobre el método del libro (nivel, a quién va dirigido y estructura de cada unidad).

## 3. Una ficha por unidad

Crea `extraido/unidades/unidad_NN.md`, con dos cifras, con esta estructura exacta:

```
# Unidad N — título / temas
## Objetivos y funciones comunicativas
## Temas y vocabulario temático      (palabra = traducción si el libro la da)
## Gramática                         (cada punto: la regla explicada clara y breve en {LENGUA_DEL_ALUMNO};
                                      las tablas y listas completas; 3-6 ejemplos del libro con traducción)
## Fonética y vocabulario especial
## Textos y diálogos                 (resumen + frases clave; los diálogos cortos útiles; notas culturales)
## Ejercicios con soluciones         (enunciado corto → respuesta; incluye los de repaso o consolidación
                                      de la unidad y sus soluciones, aunque estén al final del libro)
```

- Sé **completo en gramática y vocabulario**, porque es lo que se enseña. Sé conciso en lo demás.
- Copia el idioma que se aprende **literalmente**, corrigiendo solo los errores del OCR.
- Omite los ejercicios que dependen de dibujos, mapas o audio, y dilo en una línea.
- Si el libro tiene un apéndice gramatical, extráelo a `extraido/apendice.md` con la misma fidelidad.

## 4. Calidad del texto

El texto de los libros escaneados suele tener columnas mezcladas, letras sueltas y texto de dibujos. Cuando una regla, una tabla o un diálogo no se lean bien, **mira la imagen de la página**:

- DjVu: `ddjvu -format=pnm -page=N libro/X.djvu /tmp/p.pnm`, y convierte a PNG con `sips -s format png` en macOS, o con `convert` o `pnmtopng`.
- PDF: `pdftoppm -f N -l N -png -r 150 libro/X.pdf /tmp/p`.

Si después de mirar la imagen algo sigue sin leerse, márcalo `[ilegible]` y **no lo adivines**. En el paso 2 lo marcado así no se usa.

## 5. Reparto

Si puedes usar subagentes, lanza uno por cada 3 unidades, en paralelo, y otro para el temario y el apéndice. Dale a cada uno: este prompt, sus páginas exactas (del mapa del punto 1), dónde están las soluciones de sus unidades y la ruta de salida.

## 6. Entrega

Termina con una lista de los archivos, su tamaño y los problemas encontrados: páginas ilegibles, erratas del libro, soluciones que faltan o enunciados que solo se pueden deducir de la solución.
