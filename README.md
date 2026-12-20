# Profesor de idiomas en ChatGPT, a partir de tu propio libro

Convierte **tu libro de texto de idiomas** en un **profesor particular dentro de un Proyecto de ChatGPT** que:

- sigue el libro **clase a clase**, en orden;
- se usa **hablando**, con el modo voz, y funciona en el **plan gratuito**;
- **recuerda por dónde vas** aunque abras un chat nuevo cada día;
- **se adapta a ti**: apunta tus errores frecuentes y tus preferencias sin llenar la memoria.

Sirve para **cualquier idioma** y **cualquier libro**. Lo pensamos para que una persona mayor y no técnica aprenda portugués por voz, pero el método es general.

> **Este repositorio no contiene clases ni contenido de ningún libro.** Es el esqueleto: plantillas, prompts y scripts para que generes **tu** profesor a partir de **tu** libro. Ver [Aviso legal](#aviso-legal).

---

## Cómo funciona

```
Tu libro (PDF/DjVu)
   │  scripts/extraer_texto.sh
   ▼
Texto por página ──► prompts/01_EXTRAER_UNIDADES.md ──► una ficha limpia por unidad
                                                          │
                     prompts/02_ESCRIBIR_CLASES.md ◄──────┘
                                   │
                                   ▼
                      clases cortas con código (U03-C2)
                                   │  prompts/03_REVISAR_CLASES.md
                                   │  scripts/ensamblar.py + scripts/verificar.py
                                   ▼
          5 archivos + instrucciones ──► Proyecto de ChatGPT (plan gratis)
```

**El profesor** son unas instrucciones que se pegan en el proyecto, más **5 archivos**, que es el máximo del plan gratis:

| Archivo | Para qué sirve |
|---|---|
| `1_GUIA_DEL_PROFESOR.md` | Mapa del curso, método, protocolo de memoria, qué hacer en cada caso |
| `2_CLASES_…`, `3_CLASES_…`, `4_CLASES_…` | Las clases, repartidas en tres archivos |
| `5_CUADERNO_DE_LA_ALUMNA.md` | Ficha del alumno: por dónde va, preferencias y errores (25 líneas como máximo) |

**Las clases** duran 10-15 minutos, que es lo que cabe en la voz gratis, y tratan un solo punto de gramática cada una. Tienen un código que se puede decir en voz alta: «unidad 3, clase 2». Cada unidad del libro se divide en 4-6 clases y un repaso.

**La memoria tiene tres niveles**, porque ninguno es fiable solo:
1. **Automático:** la memoria «solo del proyecto» de ChatGPT.
2. **Hablado:** al terminar, el profesor dice la próxima clase y el alumno la apunta en un papel.
3. **Escrito:** al terminar, el profesor escribe el *cuaderno* actualizado, que de vez en cuando se copia al archivo 5.

---

## Qué necesitas

- **Tu libro**, en un formato del que se pueda sacar el texto (PDF o DjVu). Tiene que ser un libro que hayas conseguido de forma legal.
- Un **agente de IA que lea y escriba archivos** en tu ordenador, por ejemplo [Claude Code](https://claude.com/claude-code). Los prompts de `prompts/` están escritos para él. Se puede hacer a mano con un chat normal, pero es mucho trabajo.
- Python 3 y, según el formato del libro, `djvulibre`, `poppler` (`pdftotext`) o `tesseract` (OCR).
- Una cuenta gratuita de ChatGPT para el alumno.

Coste aproximado con un agente: una tarde. Un libro de 15 unidades da unas 100 clases.

---

## Paso a paso

### 1. Prepara la carpeta
```bash
git clone https://github.com/automatizamateo/profe-idiomas-chatgpt.git mi-profesor
cd mi-profesor
mkdir libro
# copia tu libro dentro de libro/  (está en .gitignore: no se sube nunca)
```

### 2. Rellena la configuración
Abre [`CONFIG.md`](CONFIG.md) y rellena el idioma, la variante (por ejemplo, *portugués de Portugal*), la lengua del alumno, el libro, el número de unidades y el nivel. Todos los prompts leen ese archivo.

### 3. Saca el texto del libro
```bash
bash scripts/extraer_texto.sh "libro/mi_libro.pdf"
# crea extraido/paginas/p001.txt, p002.txt, …
```
Si el libro es un escaneo sin texto, el script usa OCR. Mira las opciones dentro del script.

### 4. Genera el curso con el agente
Abre el agente en la carpeta y pásale los prompts **en orden**. Cada uno explica lo que hace y lo que entrega:

1. [`prompts/00_PLAN_GENERAL.md`](prompts/00_PLAN_GENERAL.md): el contexto y las reglas. Se lee siempre primero.
2. [`prompts/01_EXTRAER_UNIDADES.md`](prompts/01_EXTRAER_UNIDADES.md): del texto bruto a una ficha limpia por unidad y un temario.
3. [`prompts/02_ESCRIBIR_CLASES.md`](prompts/02_ESCRIBIR_CLASES.md): de las fichas a las clases.
4. [`prompts/03_REVISAR_CLASES.md`](prompts/03_REVISAR_CLASES.md): revisión de fidelidad y corrección.

### 5. Ensambla y verifica
```bash
python3 scripts/ensamblar.py     # junta las clases en 3 archivos y escribe el mapa en la guía
python3 scripts/verificar.py     # debe terminar en «Todo correcto»
```
El resultado queda en `salida/`: `salida/instrucciones/` y `salida/archivos/`.

### 6. Instálalo en ChatGPT
Sigue [`docs/INSTALAR_EN_CHATGPT.md`](docs/INSTALAR_EN_CHATGPT.md). Lleva unos 20 minutos y termina con una prueba de humo.

### 7. Úsalo
Imprime [`docs/USO_DIARIO.md`](docs/USO_DIARIO.md) para el alumno. El mantenimiento, unos 2 minutos por unidad, está en [`docs/MANTENIMIENTO.md`](docs/MANTENIMIENTO.md).

---

## Estructura

```
CONFIG.md                  ← rellenas esto primero
plantillas/                ← instrucciones, guía, cuaderno y formato de clase, con {MARCADORES}
prompts/                   ← órdenes para el agente, en orden
scripts/
  extraer_texto.sh         ← PDF/DjVu → texto por página
  ensamblar.py             ← clases → 3 archivos + mapa en la guía + instrucciones rellenas
  verificar.py             ← comprobaciones automáticas
docs/                      ← instalación, uso diario, mantenimiento, diseño
```

Lo generado (`libro/`, `extraido/`, `clases/`, `salida/`) está en `.gitignore`.

---

## Límites conocidos (plan gratis de ChatGPT, diciembre de 2026)

- **5 archivos por proyecto.** Por eso son exactamente 5.
- **Tiempo de voz diario limitado.** OpenAI no publica la cifra. Una clase de 10-15 minutos cabe; dos seguidas, quizá no.
- **No hay acento configurable en la voz.** El acento se fija con las instrucciones, escritas también en el idioma que se aprende. Ver [`docs/DISENO.md`](docs/DISENO.md#acento-y-variante).
- **La memoria entre chats no es 100 % fiable.** Por eso hay tres niveles.
- No se ha encontrado un límite oficial de caracteres para las instrucciones del proyecto. Por eso hay una versión completa y una mini.

---

## Aviso legal

- Los libros de texto tienen copyright. **No subas tu libro, el texto extraído ni las clases generadas a ningún repositorio público.** Las clases llevan ejemplos, ejercicios y soluciones del libro. El `.gitignore` ya excluye esas carpetas.
- Usa este método solo con libros que tengas de forma legal, y para tu uso personal.
- Este repositorio solo contiene material original: plantillas, prompts, scripts y documentación.
- No es asesoramiento legal. Si dudas, consulta las condiciones de tu libro.

## Licencia

[MIT](LICENSE): usa, copia y adapta este esqueleto libremente.
