# Formato obligatorio de una clase

Cada clase es una sección autocontenida, para que la búsqueda en archivos de ChatGPT la encuentre sola. Copia esta plantilla tal cual: los títulos de las secciones tienen que ser exactos, porque `scripts/verificar.py` los comprueba.

```markdown
## U03-C2 · Unidad 3, clase 2 · <título corto>
ID: U03-C2 | Anterior: U03-C1 | Siguiente: U03-C3
Objetivo: <una frase: qué sabrá decir al acabar>
Repaso de entrada:
1. <pregunta oral sobre la clase anterior> → <respuesta>
2. <pregunta> → <respuesta>

### Explicación (para decirla en voz alta)
<la regla en 3–8 frases cortas, en la lengua del alumno, sin tablas ni símbolos; las formas en el idioma que se aprende>

### Ejemplos del libro
- <frase en el idioma que se aprende> — <traducción>
(4 a 6)

### Vocabulario de hoy
- <palabra> = <traducción>
(8 a 12)

### Práctica oral (pregunta → respuesta esperada)
1. <consigna breve> → <respuesta correcta y completa>
(8 a 10 ítems, de fácil a difícil; primero los del libro, después los nuevos marcados «(extra)»)

### Conversación
<situación de juego de rol de 4–6 turnos ligada al tema de la unidad, con 3 frases modelo>

### Errores típicos de <hablantes de la lengua del alumno>
- <falso amigo o calco relevante para ESTE punto>
(2 o 3)

### Cierre
Frase para decir: «Hoy hemos terminado la unidad 3, clase 2. La próxima es la unidad 3, clase 3».
```

## Reglas

- **Códigos:** `U01-C1` … `U15-C6` para las clases y `U01-R` para el repaso de cada unidad. Siempre con dos cifras de unidad.
- **Cadena:** la primera clase del curso tiene `Anterior: INICIO` y el último repaso, `Siguiente: FIN`. La C1 de cada unidad va detrás del repaso de la unidad anterior.
- **Repaso:** su cabecera es `## U03-R · Unidad 3, repaso · <título>` y se cierra con «…terminado la unidad 3, repaso…». Usa los ejercicios de repaso o consolidación del libro, si los hay.
- **Para el oído:** en «Explicación» no hay tablas, flechas, abreviaturas ni símbolos fonéticos. La pronunciación se describe comparando con la lengua del alumno.
- **Fidelidad:** «Ejemplos del libro» y las respuestas de la práctica sin «(extra)» salen del libro. Lo nuevo va marcado «(extra)» y practica exactamente el punto de la clase.
- **Duración:** 10-15 minutos hablados como máximo, con el cierre incluido. Si un punto no cabe, se parte en dos clases.
- El título de la sección de errores puede adaptarse («Errores típicos de hispanohablantes», «…de anglohablantes»), pero tiene que empezar por `### Errores típicos`.
