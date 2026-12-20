#!/usr/bin/env python3
"""Ensambla el profesor para ChatGPT.

Lee CONFIG.md, las plantillas y las clases de clases/*.md, y escribe en salida/:
  salida/instrucciones/INSTRUCCIONES_COMPLETAS.md y INSTRUCCIONES_MINI.md  (marcadores rellenos)
  salida/archivos/1_GUIA_DEL_PROFESOR.md   (con el mapa del curso)
  salida/archivos/2_CLASES_Uxx-Uyy.md, 3_…, 4_…   (las unidades repartidas en 3 archivos)
  salida/archivos/5_CUADERNO.md   (solo si no existe: nunca pisa un cuaderno ya rellenado)

Uso: python3 scripts/ensamblar.py
"""
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
CAB = re.compile(r"^## (U(\d\d)-(?:C\d+|R)) · (.*)$", re.M)


def leer_config():
    cfg = {}
    texto = (RAIZ / "CONFIG.md").read_text(encoding="utf-8").split("\n---", 1)[0]
    for linea in texto.splitlines():
        m = re.match(r"^([A-Z_]+):\s*(.*)$", linea)
        if m:
            cfg[m.group(1)] = m.group(2).strip()
    return cfg


def rellenar(texto, cfg):
    def sub(m):
        clave = m.group(1)
        if clave not in cfg:
            sys.exit(f"Falta {clave} en CONFIG.md")
        return cfg[clave]
    return re.sub(r"\{([A-Z_]+)\}", sub, texto)


def orden(cid):
    u, c = int(cid[1:3]), cid[4:]
    return (u, 999 if c == "R" else int(c[1:]))


def leer_clases():
    clases = {}
    archivos = sorted(p for p in (RAIZ / "clases").glob("*.md") if p.name != "EXTRA_GUIA.md")
    if not archivos:
        sys.exit("No hay clases en clases/*.md (ver prompts/02_ESCRIBIR_CLASES.md)")
    for p in archivos:
        t = p.read_text(encoding="utf-8")
        ms = list(CAB.finditer(t))
        for i, m in enumerate(ms):
            fin = ms[i + 1].start() if i + 1 < len(ms) else len(t)
            bloque = re.sub(r"\n-{3,}\s*$", "", t[m.start():fin].rstrip()).rstrip()
            cid = m.group(1)
            if cid in clases:
                sys.exit(f"ID duplicado: {cid} (en {p.name})")
            titulo = m.group(3).split(" · ", 1)[-1].strip()
            clases[cid] = (titulo, bloque)
    return clases


def repartir(unidades, partes=3):
    """Reparte las unidades en `partes` grupos consecutivos de tamaño parecido."""
    n = len(unidades)
    cortes = [round(n * k / partes) for k in range(partes + 1)]
    return [unidades[cortes[k]:cortes[k + 1]] for k in range(partes) if cortes[k] < cortes[k + 1]]


def main():
    cfg = leer_config()
    clases = leer_clases()
    ids = sorted(clases, key=orden)
    unidades = sorted({int(i[1:3]) for i in ids})
    grupos = repartir(unidades)
    if len(grupos) != 3:
        sys.exit("Hacen falta al menos 3 unidades para repartir en 3 archivos")

    sal = RAIZ / "salida"
    arch = sal / "archivos"
    ins = sal / "instrucciones"
    arch.mkdir(parents=True, exist_ok=True)
    ins.mkdir(parents=True, exist_ok=True)
    for viejo in arch.glob("[234]_CLASES_*.md"):
        viejo.unlink()

    mapa = []
    for k, grupo in enumerate(grupos):
        num = k + 2
        a, b = grupo[0], grupo[-1]
        nombre = f"{num}_CLASES_U{a:02d}-U{b:02d}.md"
        mis = [i for i in ids if a <= int(i[1:3]) <= b]
        out = [
            f"# CLASES — Unidades {a} a {b}", "",
            f"Archivo {num} del curso «{cfg.get('LIBRO', '')}». Cada clase se busca por su código, "
            f"por ejemplo U{a:02d}-C2 (unidad {a}, clase 2). Cada clase es independiente: lee solo la del día.",
            "", "## Índice de este archivo",
        ]
        out += [f"- {i} — {clases[i][0]}" for i in mis]
        out += ["", "---", "", "\n\n---\n\n".join(clases[i][1] for i in mis)]
        (arch / nombre).write_text("\n".join(out) + "\n", encoding="utf-8")
        u_actual = None
        for i in mis:
            if i[:3] != u_actual:
                u_actual = i[:3]
                mapa.append(f"\n**Unidad {int(u_actual[1:])}** (archivo {num})")
            mapa.append(f"- {i} — {clases[i][0]} — archivo {num}")
        print(f"  {nombre}: {len(mis)} clases")

    extra_p = RAIZ / "clases" / "EXTRA_GUIA.md"
    extra = extra_p.read_text(encoding="utf-8").strip() if extra_p.exists() else ""
    plantillas = RAIZ / "plantillas"
    guia = (plantillas / "GUIA_DEL_PROFESOR.md").read_text(encoding="utf-8")
    guia = guia.replace("{{MAPA}}", "\n".join(mapa).strip()).replace("{{EXTRA}}", extra)
    (arch / "1_GUIA_DEL_PROFESOR.md").write_text(rellenar(guia, cfg).rstrip() + "\n", encoding="utf-8")

    cuaderno = arch / "5_CUADERNO.md"
    if not cuaderno.exists():
        cuaderno.write_text(rellenar((plantillas / "CUADERNO.md").read_text(encoding="utf-8"), cfg), encoding="utf-8")
        print("  5_CUADERNO.md creado (rellena el nombre antes de subirlo)")
    else:
        print("  5_CUADERNO.md ya existía: no se toca")

    for nombre in ["INSTRUCCIONES_COMPLETAS.md", "INSTRUCCIONES_MINI.md"]:
        t = rellenar((plantillas / nombre).read_text(encoding="utf-8"), cfg)
        (ins / nombre).write_text(t, encoding="utf-8")
        print(f"  {nombre}: {len(t)} caracteres")

    print(f"\n{len(ids)} clases ensambladas en {sal}. Ahora: python3 scripts/verificar.py")


if __name__ == "__main__":
    main()
