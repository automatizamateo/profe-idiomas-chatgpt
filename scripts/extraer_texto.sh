#!/usr/bin/env bash
# Extrae el texto de un libro (PDF o DjVu) a extraido/paginas/pNNN.txt, una página por archivo.
#
# Uso:  bash scripts/extraer_texto.sh libro/mi_libro.pdf [idioma_ocr]
#   idioma_ocr (opcional, solo si hace falta OCR): código de tesseract, p. ej. por, eng, fra, spa, deu.
#                Por defecto: eng. Se pueden combinar: por+spa
#
# Requisitos:
#   DjVu: djvulibre (djvused, djvutxt, ddjvu)     macOS: brew install djvulibre
#   PDF:  poppler (pdfinfo, pdftotext, pdftoppm)  macOS: brew install poppler
#   OCR:  tesseract + idiomas                     macOS: brew install tesseract tesseract-lang
#
# Si una página sale con menos de MIN_CHARS caracteres (escaneo sin capa de texto), se le aplica OCR.

set -euo pipefail

LIBRO="${1:?Uso: bash scripts/extraer_texto.sh libro/archivo.(pdf|djvu) [idioma_ocr]}"
OCR_LANG="${2:-eng}"
MIN_CHARS=40
SALIDA="extraido/paginas"
TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT

mkdir -p "$SALIDA"
ext="${LIBRO##*.}"; ext="$(echo "$ext" | tr '[:upper:]' '[:lower:]')"

case "$ext" in
  djvu)
    command -v djvutxt >/dev/null || { echo "Falta djvulibre (brew install djvulibre)"; exit 1; }
    N=$(djvused "$LIBRO" -e 'n')
    ;;
  pdf)
    command -v pdftotext >/dev/null || { echo "Falta poppler (brew install poppler)"; exit 1; }
    N=$(pdfinfo "$LIBRO" | awk '/^Pages:/ {print $2}')
    ;;
  *) echo "Formato no soportado: .$ext (usa PDF o DjVu)"; exit 1 ;;
esac

echo "Páginas: $N"
ocr_hechas=0
for i in $(seq 1 "$N"); do
  out="$SALIDA/p$(printf %03d "$i").txt"
  if [ "$ext" = "djvu" ]; then
    djvutxt --page="$i" "$LIBRO" > "$out" 2>/dev/null || : > "$out"
  else
    pdftotext -f "$i" -l "$i" -layout "$LIBRO" "$out" 2>/dev/null || : > "$out"
  fi

  if [ "$(wc -m < "$out" | tr -d ' ')" -lt "$MIN_CHARS" ]; then
    if command -v tesseract >/dev/null; then
      if [ "$ext" = "djvu" ]; then
        ddjvu -format=tiff -page="$i" "$LIBRO" "$TMP/p.tif" 2>/dev/null || continue
      else
        pdftoppm -f "$i" -l "$i" -r 300 -tiff "$LIBRO" "$TMP/p" 2>/dev/null || continue
        mv "$TMP"/p*.tif "$TMP/p.tif" 2>/dev/null || continue
      fi
      tesseract "$TMP/p.tif" "${out%.txt}" -l "$OCR_LANG" >/dev/null 2>&1 || true
      ocr_hechas=$((ocr_hechas+1))
    fi
  fi
  printf '\r%s/%s' "$i" "$N"
done
echo
echo "Hecho: $N páginas en $SALIDA ($ocr_hechas con OCR)."
echo "Siguiente paso: prompts/01_EXTRAER_UNIDADES.md"
