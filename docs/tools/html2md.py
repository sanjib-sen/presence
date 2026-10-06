"""Convert the pages served by the Seed itself into Markdown (verbatim content)."""
import re, sys
from markdownify import markdownify as md

def convert(path):
    s = open(path, encoding="utf-8", errors="replace").read()
    s = re.sub(r"<script.*?</script>|<style.*?</style>|<svg.*?</svg>|<head.*?</head>", "", s, flags=re.S)
    # code samples use <span class="c"> for comments; keep text only
    out = md(s, heading_style="ATX", bullets="-", code_language="bash", strip=["a", "button", "input", "select", "textarea", "label"])
    out = re.sub(r"[ \t]+\n", "\n", out)
    out = re.sub(r"\n{3,}", "\n\n", out)
    return out.strip() + "\n"

if __name__ == "__main__":
    sys.stdout.write(convert(sys.argv[1]))
