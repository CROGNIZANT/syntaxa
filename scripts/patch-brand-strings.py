#!/usr/bin/env python3
"""Erase upstream's product name from user-visible strings in the packaged tree.

The editor's theme picker, command palette, settings descriptions, About dialog
and extension listings all read display strings from NLS bundles and extension
metadata. Upstream ships those with "Visual Studio Code", "Visual Studio" and
"VS Code" in them, so branding the launcher and the logos alone still leaves the
old name all over the UI.

This rewrites display strings only, while leaving URLs, settings keys, command
IDs, theme IDs, file paths and code identifiers alone:

    python3 scripts/patch-brand-strings.py <packaged-vscode-reh-dir>

It is idempotent, and reports how many strings it changed. The same scrub is
applied to the translated NLS bundles by build-nls-bundles.py, which starts
from the English array this script produces.
"""

import json
import pathlib
import re
import sys

BRAND = re.compile(r"(?i:Visual[\s\u00a0]+Studio(?:[\s\u00a0]+Code)?|VS[\s\u00a0]+Code)")
# Keep URLs, deep links, domains and Product/camel-case identifiers intact.
PROTECTED = re.compile(
    r"https?://[^\s)\"'<>]+|vscode://[^\s)\"'<>]+|"
    r"(?:code\.)?visualstudio\.com|vscode\.dev|VSCode[A-Za-z0-9_-]*|VSCODE[A-Za-z0-9_]*|"
    r"github\.com/microsoft/[A-Za-z0-9._-]+"
)
STRING_LITERAL = re.compile(r'"((?:[^"\\]|\\.)*)"')
DISPLAY_FIELDS = {"displayName", "description", "label", "title", "shortDescription"}
THEME_FIELDS = {"name", "description"}


def scrub(value: str) -> str:
    if not BRAND.search(value):
        return value
    slots = []

    def hide(match):
        slots.append(match.group(0))
        return f"\x00{len(slots) - 1}\x00"

    safe = PROTECTED.sub(hide, value)
    safe = BRAND.sub("Syntaxa", safe)
    return re.sub(r"\x00(\d+)\x00", lambda m: slots[int(m.group(1))], safe)


def scrub_json_values(obj, fields=None):
    """Rewrite string values; `fields` limits which object keys are visited."""
    changed = 0

    def visit(node):
        nonlocal changed
        if isinstance(node, dict):
            for key, value in node.items():
                if isinstance(value, str):
                    if fields is not None and key not in fields:
                        continue
                    new = scrub(value)
                    if new != value:
                        node[key] = new
                        changed += 1
                else:
                    visit(value)
        elif isinstance(node, list):
            for i, value in enumerate(node):
                if isinstance(value, str):
                    new = scrub(value)
                    if new != value:
                        node[i] = new
                        changed += 1
                else:
                    visit(value)

    visit(obj)
    return changed


def scrub_json_literals(text: str) -> tuple[str, int]:
    """Rewrite JSON string values without parsing/reserialising the whole file."""
    changed = 0

    def replace(match):
        nonlocal changed
        raw = match.group(1)
        new = scrub(raw)
        if new != raw:
            changed += 1
            return '"' + new + '"'
        return match.group(0)

    return STRING_LITERAL.sub(replace, text), changed


def main():
    if len(sys.argv) != 2:
        sys.exit("usage: patch-brand-strings.py <packaged-vscode-reh-dir>")
    tree = pathlib.Path(sys.argv[1])
    if not (tree / "product.json").is_file():
        sys.exit(f"not a packaged server tree: {tree}")

    total = 0
    touched = []
    candidates = sorted(tree.rglob("*.json"))
    nls_js = tree / "out/nls.messages.js"
    if nls_js.is_file():
        candidates.append(nls_js)
    for path in candidates:
        if path.is_symlink() or not path.is_file():
            continue
        rel = path.relative_to(tree).as_posix()
        name = path.name
        try:
            text = path.read_text(encoding="utf-8")
        except (UnicodeDecodeError, OSError):
            continue
        if "Visual Studio" not in text and "VS Code" not in text and "VS code" not in text:
            continue

        if name in ("nls.messages.json", "nls.messages.js") or name.startswith("package.nls") or rel.startswith("nls/"):
            new_text, count = scrub_json_literals(text)
            fields = None
        elif name == "nls.metadata.json":
            # `keys` drives NLS lookup; only `messages` holds display text.
            try:
                data = json.loads(text)
            except ValueError:
                continue
            count = scrub_json_values(data.get("messages", {}))
            new_text = json.dumps(data, ensure_ascii=False, separators=(",", ":")) + "\n"
        elif name == "product.json":
            new_text, count = scrub_json_literals(text)
            fields = None
        elif "/themes/" in "/" + rel:
            try:
                data = json.loads(text)
            except ValueError:
                continue
            count = scrub_json_values(data, THEME_FIELDS)
            new_text = json.dumps(data, ensure_ascii=False, indent=2) + "\n"
        elif name == "package.json":
            try:
                data = json.loads(text)
            except ValueError:
                continue
            count = scrub_json_values(data, DISPLAY_FIELDS)
            new_text = json.dumps(data, ensure_ascii=False, indent=2) + "\n"
        else:
            continue

        if count:
            path.write_text(new_text, encoding="utf-8")
            total += count
            touched.append(f"  {rel}: {count}")

    # Microsoft's sign-in extension embeds its completion-page HTML as a JS
    # string; media/index.html alone is not the only copy of that markup.
    ms_ext = tree / "extensions/microsoft-authentication/dist/extension.js"
    if ms_ext.is_file():
        text = ms_ext.read_text(encoding="utf-8")
        old = '<a class="branding" href="https://code.visualstudio.com/">\n\t\tVisual Studio Code\n\t</a>'
        if old in text:
            ms_ext.write_text(text.replace(old, '<div class="branding">Syntaxa</div>'), encoding="utf-8")
            total += 1
            touched.append("  extensions/microsoft-authentication/dist/extension.js: 1")

    print(f"  rewrote {total} user-visible brand strings in {len(touched)} files")
    for line in touched:
        print(line)


if __name__ == "__main__":
    main()
