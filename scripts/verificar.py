#!/usr/bin/env python3
"""Comprueba salida/ antes de subirla a ChatGPT. Uso: python3 scripts/verificar.py"""
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
ARCH = RAIZ / "salida" / "archivos"
INSTR = RAIZ / "salida" / "instrucciones"
TOPE_COMPLETAS = 4000   # no hay límite oficial publicado; si ChatGPT no lo acepta, usa la MINI
TOPE_MINI = 1500
SECCIONES = [
    "Objetivo:", "Repaso de entrada", "### Explicación (para decirla en voz alta)",
    "### Ejemplos del libro", "### Vocabulario de hoy",
    "### Práctica oral (pregunta → respuesta esperada)", "### Conversación",
    "### Errores típicos", "### Cierre",
]
PROHIBIDAS = re.compile(r"\[ilegible\]|\[illegible\]|\bilegible\b|\bincierto\b|\bdudoso\b", re.I)
CAB = re.compile(r"^## (U\d\d-(?:C\d+|R)) · ", re.M)
errores = []
err = errores.append


def orden(i):
    return (int(i[1:3]), 999 if i[4:] == "R" else int(i[5:]))


if not ARCH.exists():
    sys.exit("No existe salida/archivos. Ejecuta antes: python3 scripts/ensamblar.py")

archivos = sorted(p.name for p in ARCH.iterdir() if p.is_file() and not p.name.startswith("."))
if len(archivos) != 5:
    err(f"Hay {len(archivos)} archivos en salida/archivos, deben ser 5 (límite del plan gratis): {archivos}")

clases = {}
for p in sorted(ARCH.glob("[234]_CLASES_*.md")):
    texto = p.read_text(encoding="utf-8")
    for m in PROHIBIDAS.finditer(texto):
        err(f"{p.name}: marca '{m.group(0)}' cerca de «{texto[max(0, m.start()-40):m.end()+20]!r}»")
    if re.search(r"\{[A-Z_]+\}", texto):
        err(f"{p.name}: quedan marcadores {{…}} sin rellenar")
    trozos = CAB.split(texto)
    for i in range(1, len(trozos), 2):
        cid = trozos[i]
        if cid in clases:
            err(f"ID duplicado: {cid}")
        clases[cid] = (p.name, trozos[i + 1])

if not clases:
    err("No hay clases en salida/archivos/[234]_CLASES_*.md")

for cid, (nombre, cuerpo) in clases.items():
    pos = -1
    for s in SECCIONES:
        q = cuerpo.find(s)
        if q < 0:
            err(f"{cid}: falta la sección «{s}»")
        elif q < pos:
            err(f"{cid}: la sección «{s}» está fuera de orden")
        pos = max(pos, q)
    m = re.search(r"### Práctica oral.*?\n(.*?)(?=\n### )", cuerpo, re.S)
    if m:
        items = [l for l in m.group(1).splitlines() if re.match(r"^\s*\d+\.", l)]
        if not 8 <= len(items) <= 10:
            err(f"{cid}: práctica con {len(items)} ítems (deben ser 8-10)")
        if any("→" not in l for l in items):
            err(f"{cid}: hay ítems de práctica sin «→»")
    if not re.search(rf"ID: {cid} \| Anterior: \S+ \| Siguiente: \S+", cuerpo):
        err(f"{cid}: línea «ID: … | Anterior: … | Siguiente: …» mal formada")

ids = sorted(clases, key=orden)
unidades = sorted({int(i[1:3]) for i in ids})
if unidades and unidades != list(range(1, unidades[-1] + 1)):
    err(f"Faltan unidades: {sorted(set(range(1, unidades[-1] + 1)) - set(unidades))}")
for u in unidades:
    if f"U{u:02d}-R" not in clases:
        err(f"Falta el repaso U{u:02d}-R")
    n = sum(1 for i in ids if i.startswith(f"U{u:02d}-C"))
    if not 4 <= n <= 6:
        err(f"Unidad {u}: {n} clases (deben ser 4-6)")
for k, cid in enumerate(ids):
    m = re.search(r"Anterior: (\S+) \| Siguiente: (\S+)", clases[cid][1])
    if not m:
        continue
    ant = "INICIO" if k == 0 else ids[k - 1]
    sig = "FIN" if k == len(ids) - 1 else ids[k + 1]
    if m.group(1) != ant:
        err(f"{cid}: Anterior es {m.group(1)}, debería ser {ant}")
    if m.group(2) != sig:
        err(f"{cid}: Siguiente es {m.group(2)}, debería ser {sig}")

guia_p = ARCH / "1_GUIA_DEL_PROFESOR.md"
if guia_p.exists():
    guia = guia_p.read_text(encoding="utf-8")
    if re.findall(r"^- (U\d\d-(?:C\d+|R)) — ", guia, re.M) != ids:
        err("El mapa de la guía no coincide con las clases: vuelve a ejecutar ensamblar.py")
    if re.search(r"\{\{?[A-Z_]+\}?\}", guia):
        err("La guía tiene marcadores sin rellenar")
else:
    err("Falta 1_GUIA_DEL_PROFESOR.md")

cuad_p = ARCH / "5_CUADERNO.md"
if cuad_p.exists() and len(cuad_p.read_text(encoding="utf-8").strip().splitlines()) > 25:
    err("El cuaderno pasa de 25 líneas")

for nombre, tope in [("INSTRUCCIONES_COMPLETAS.md", TOPE_COMPLETAS), ("INSTRUCCIONES_MINI.md", TOPE_MINI)]:
    p = INSTR / nombre
    if not p.exists():
        err(f"Falta salida/instrucciones/{nombre}")
        continue
    t = p.read_text(encoding="utf-8")
    if len(t) > tope:
        err(f"{nombre}: {len(t)} caracteres (tope {tope})")
    if re.search(r"\{[A-Z_]+\}", t):
        err(f"{nombre}: quedan marcadores sin rellenar")

print(f"Clases: {len(clases)} · Unidades: {len(unidades)}")
for nombre in archivos:
    print(f"  {nombre}: {(ARCH / nombre).stat().st_size / 1024:.0f} KB")
if errores:
    print(f"\n{len(errores)} problema(s):")
    for e in errores:
        print(" -", e)
    sys.exit(1)
print("\nTodo correcto.")
