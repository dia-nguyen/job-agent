#!/usr/bin/env bash
# generate-pdf.sh — Convert markdown to ATS-friendly PDF
# Usage: ./scripts/generate-pdf.sh <type> <input.md> <output.pdf>
#   type: "resume" or "cover-letter"
#
# Resume: md-to-html.py preprocessor → Chrome headless
# Cover letter: pandoc → Chrome headless
#
# Requires: python3, pandoc, Google Chrome
# Install pandoc: brew install pandoc

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
TEMPLATES_DIR="$SCRIPT_DIR/../templates"

TYPE="${1:?Usage: generate-pdf.sh <resume|cover-letter> <input.md> <output.pdf>}"
INPUT="${2:?Missing input markdown file}"
OUTPUT="${3:?Missing output PDF path}"

if [[ ! -f "$INPUT" ]]; then
  echo "Error: Input file not found: $INPUT"
  exit 1
fi

# Select CSS based on type
case "$TYPE" in
  resume)
    CSS="$TEMPLATES_DIR/resume.css"
    ;;
  cover-letter)
    CSS="$TEMPLATES_DIR/cover-letter.css"
    ;;
  *)
    echo "Error: Type must be 'resume' or 'cover-letter', got: $TYPE"
    exit 1
    ;;
esac

if [[ ! -f "$CSS" ]]; then
  echo "Error: CSS template not found: $CSS"
  exit 1
fi

# Create output directory if needed
mkdir -p "$(dirname "$OUTPUT")"

CHROME="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

if [[ "$TYPE" == "resume" ]]; then
  # ═══ Resume: Python preprocessor → structured HTML → Chrome headless ═══
  # Chrome has full CSS support (fonts, flexbox, var()) unlike wkhtmltopdf
  TEMP_HTML=$(mktemp /tmp/pdf-gen-XXXXXX.html)
  trap 'rm -f "$TEMP_HTML"' EXIT

  echo "Generating resume PDF..."
  python3 "$SCRIPT_DIR/md-to-html.py" "$INPUT" "$CSS" > "$TEMP_HTML"
  "$CHROME" \
    --headless \
    --disable-gpu \
    --no-sandbox \
    --print-to-pdf="$OUTPUT" \
    --print-to-pdf-no-header \
    --no-pdf-header-footer \
    "file://$TEMP_HTML"

else
  # ═══ Cover letter: pandoc → HTML → Chrome headless ═══
  TEMP_INPUT=$(mktemp /tmp/pdf-gen-XXXXXX.md)
  TEMP_HTML=$(mktemp /tmp/pdf-gen-XXXXXX.html)
  trap 'rm -f "$TEMP_INPUT" "$TEMP_HTML"' EXIT

  # Remove YAML frontmatter (--- ... ---) and strip contact line (email | url | github)
  awk '
    BEGIN { in_front=0; front_done=0 }
    /^---$/ && !front_done {
      if (in_front) { front_done=1; next }
      else { in_front=1; next }
    }
    front_done || !in_front { print }
  ' "$INPUT" | grep -v -E '.+@.+\|' > "$TEMP_INPUT"

  # Derive PDF title from input filename (e.g. "Pulley - Frontend Engineer II, Core Product")
  PDF_TITLE=$(basename "$INPUT" .md | sed 's/ Resume$//')

  echo "Generating cover letter PDF..."
  pandoc "$TEMP_INPUT" \
    --css="$CSS" \
    --metadata title="$PDF_TITLE" \
    --standalone \
    -o "$TEMP_HTML"

  "$CHROME" \
    --headless \
    --disable-gpu \
    --no-sandbox \
    --print-to-pdf="$OUTPUT" \
    --print-to-pdf-no-header \
    --no-pdf-header-footer \
    "file://$TEMP_HTML"
fi

echo "✓ PDF saved to: $OUTPUT"
