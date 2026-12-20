# Decisiones de diseño

Cada decisión responde a un límite del **plan gratuito** de ChatGPT o del **modo voz**.

| Decisión | Motivo |
|---|---|
| Exactamente 5 archivos | El plan gratis admite 5 archivos por proyecto |
| Clases de 10-15 minutos con un solo punto de gramática | El tiempo de voz gratis es limitado: una clase cabe seguro |
| Códigos pronunciables (U03-C2) | Quien aprende puede decir por dónde va de palabra |
| Mapa del curso en la guía | El profesor sabe cuál es la siguiente clase sin abrir los archivos grandes |
| El profesor busca solo la clase del día | Ahorra contexto, y la voz funciona mejor con poco contexto |
| Memoria en tres niveles | La memoria automática de ChatGPT no es 100 % fiable entre chats |
| Cuaderno de 25 líneas como máximo, con topes por lista | La personalización no crece sin límite ni se come el contexto |
| Un error entra en el cuaderno solo si se repite | No se llena de despistes sueltos |
| Un chat nuevo por clase | El contexto nunca se llena |
| Instrucciones completa y mini | No hay un límite oficial publicado para el campo de instrucciones |
| Explicaciones en prosa, sin tablas ni símbolos | Se van a oír, no a leer |
| Ejemplos del libro separados de los «(extra)» | Se puede comprobar contra el libro qué es original y qué es nuevo |

## La memoria, en detalle

1. **Automático:** se crea el proyecto con memoria **solo del proyecto**. Así ChatGPT puede consultar los chats anteriores del proyecto y no mezcla nada de fuera.
2. **Hablado:** cada clase termina con «la próxima es la unidad X, clase Y». Quien aprende lo apunta. Si el profesor duda, pregunta.
3. **Escrito:** al terminar, el profesor escribe el **CUADERNO DE CLASE** completo en el chat. El siguiente chat lo encuentra en la memoria del proyecto. Además, de vez en cuando se copia al archivo 5 como copia de seguridad.

Si hay contradicción, manda esto, en este orden: lo que diga quien aprende, el cuaderno más reciente de un chat y, por último, el archivo.

## Acento y variante

La voz de ChatGPT no tiene un ajuste de acento. El modelo tiende a la variante más extendida de cada idioma: portugués de Brasil, inglés de EE. UU., español neutro o latinoamericano. Para fijar la que quieres se combinan tres cosas:

1. **Una primera línea en el idioma que se aprende** (`FRASE_DE_ACENTO`). Es lo que más influye en la voz.
2. **Reglas concretas** (`REGLAS_DE_VARIANTE`): sonidos, vocabulario y gramática típicos de la variante. Aparecen en las instrucciones, en la guía y en el cuaderno, que se lee en cada clase.
3. **Clases escritas en esa variante.** Si los ejemplos y la práctica están en la variante correcta, el modelo la imita.

Aun así no hay garantía total. La prueba de humo incluye escuchar el acento, y la solución si se desvía está en `INSTALAR_EN_CHATGPT.md`.

## Lo que se aprendió al construir el primero

El primer profesor hecho así fue de portugués europeo para una hispanohablante: 15 unidades y 104 clases. La revisión de fidelidad encontró estos fallos típicos en las clases generadas, y por eso `prompts/03_REVISAR_CLASES.md` los busca:

- reglas simplificadas que marcaban como error una forma que el libro da por correcta;
- pronunciación descrita con la variante equivocada;
- ítems de práctica que no se entienden dichos en voz alta, como fragmentos o huecos ambiguos;
- «errores típicos» que no eran errores reales.

Una revisión por muestreo, seguida de una revisión completa repartida entre varios agentes, corrigió unas 95 cosas pequeñas en 104 clases.
