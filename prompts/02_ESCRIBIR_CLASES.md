# 02 · ESCRIBIR LAS CLASES

Lee antes `prompts/00_PLAN_GENERAL.md`, `CONFIG.md`, `plantillas/FORMATO_CLASE.md`, `extraido/temario.md` y dos fichas de `extraido/unidades/` para entender el material.

**Objetivo:** convertir cada unidad en **4 a 6 clases cortas más 1 repaso**, con el formato exacto de `plantillas/FORMATO_CLASE.md`. Un archivo por unidad: `clases/clases_U01.md`, `clases/clases_U02.md`…

## 1. Diseña primero el mapa del curso

Antes de escribir ninguna clase, haz la lista de todas las clases con su código y su título, y **enséñasela al usuario**. Es la decisión que más cuesta cambiar después.

- Una clase = **un solo punto de gramática** (o un bloque de vocabulario o pronunciación) y 10-15 minutos hablados.
- Sigue el orden en que el libro presenta los contenidos.
- Si una unidad tiene más puntos que clases, junta los puntos menores (repasos, formación de palabras) con otra clase o con el repaso. No pases de 6 clases.
- Reparte el vocabulario temático y las notas culturales entre las clases, como contexto para la conversación.

## 2. Escribe una clase modelo

Escribe tú mismo una clase completa de una unidad intermedia y revísala a fondo: fidelidad, naturalidad del idioma, que se entienda en voz alta y que quepa en 15 minutos. Será el **modelo de estilo** para todas las demás. Guárdala aparte, en el sitio donde vaya a ir, y dásela a cada subagente.

## 3. Escribe todas las clases

Reglas, además de las de `plantillas/FORMATO_CLASE.md`:

- **Explicación:** prosa corta, en {LENGUA_DEL_ALUMNO}, como si la dijeras en voz alta. Compara con la lengua del alumno cuando ayude. Sin tablas ni símbolos.
- **Ejemplos del libro:** literales, salvo la actualización de ortografía, con traducción.
- **Práctica oral:** 8 a 10 ítems, de fácil a difícil, en formato `consigna → respuesta completa`. Los ejercicios de huecos del libro se convierten en preguntas orales. Cada consigna tiene que entenderse **dicha en voz alta**, sin ver nada escrito. Si hay más de una respuesta correcta, dilo. Si el libro solo da la solución, reconstruye la consigna sin cambiar la respuesta.
- **Conversación:** un juego de rol ligado al tema de la unidad, con 3 frases modelo naturales.
- **Errores típicos:** solo errores **reales** de hablantes de {LENGUA_DEL_ALUMNO}, como falsos amigos o calcos. No marques como error una forma que el libro da por correcta.
- **Variante:** todo en {VARIANTE}. Revisa sobre todo las descripciones de pronunciación, que es donde más se falla.
- No uses nada marcado `[ilegible]` ni las erratas que detectaste en el paso 1.

## 4. Notas para la guía

Si hay algo que el profesor debe saber del libro en general (ortografía antigua, apéndice gramatical, convenciones), escríbelo en `clases/EXTRA_GUIA.md` en prosa apta para voz, empezando por `## 5. Notas del libro`. `ensamblar.py` lo añade al final de la guía. Si existe `extraido/apendice.md`, resúmelo ahí con ejemplos del libro.

## 5. Comprueba

Cuando tengas todas las clases, ejecuta `python3 scripts/ensamblar.py && python3 scripts/verificar.py` y corrige hasta que diga «Todo correcto».

## 6. Entrega

Termina con el número de clases por unidad, el tamaño de los archivos y las decisiones dudosas: puntos fusionados, consignas reconstruidas o ejemplos adaptados.
