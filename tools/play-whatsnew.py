"""Play's "what's new" from release-notes/<version>/: python3 tools/play-whatsnew.py <version> <output folder>.

Play takes 500 characters per language. Each note opens with a sentence that says the essential, so notes go in
whole while they fit and by that first sentence otherwise; the ones that still don't fit are left out.
"""
import re
import sys
from pathlib import Path

LIMIT = 500
LOCALES = {"en": "en-US", "pt": "pt-PT", "es": "es-ES", "fr": "fr-FR", "de": "de-DE"}

version, out = sys.argv[1], Path(sys.argv[2])
out.mkdir(parents=True, exist_ok=True)
for lang, locale in LOCALES.items():
    source = Path("release-notes") / version / f"{lang}.md"
    notes = [re.sub(r"^- (\[\w+\] *)?", "", line) for line in source.read_text(encoding="utf-8").splitlines() if line.startswith("- ")]
    short = [re.split(r"(?<=[.!?]) ", note)[0] for note in notes]
    lines = []
    for i in range(len(notes)):
        rest = short[i + 1:]
        for text in (notes[i], short[i]):
            # Later notes come first by their opening sentence: a long one never pushes them out.
            if len("\n".join(lines + ["• " + text] + ["• " + r for r in rest])) <= LIMIT:
                lines.append("• " + text)
                break
        else:
            if len("\n".join(lines + ["• " + short[i]])) <= LIMIT:
                lines.append("• " + short[i])
    text = "\n".join(lines)
    assert text and len(text) <= LIMIT, (lang, len(text))
    (out / f"whatsnew-{locale}").write_text(text, encoding="utf-8")
    print(locale, len(text))
