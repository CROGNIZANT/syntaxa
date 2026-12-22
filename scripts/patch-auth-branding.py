#!/usr/bin/env python3
"""Replace the VSCode mark embedded in Microsoft's sign-in completion page.

That page's auth.css carries a 150x150 base64 PNG of the VSCode ribbon behind
its `.branding` link, and index.html names "Visual Studio Code" and links to
code.visualstudio.com. Both are user-visible on the sign-in/loading screen, and
neither is a file that brand_over() can replace with a copy.

    python3 scripts/patch-auth-branding.py <auth.css> <index.html> <working-logo.png>
"""

import base64
import pathlib
import re
import sys


def main():
    if len(sys.argv) != 4:
        sys.exit("usage: patch-auth-branding.py <auth.css> <index.html> <working-logo.png>")
    css_path, html_path, png_path = (pathlib.Path(p) for p in sys.argv[1:])
    for path in (css_path, html_path, png_path):
        if not path.is_file():
            sys.exit(f"missing file: {path}")

    data_uri = "data:image/png;base64," + base64.b64encode(png_path.read_bytes()).decode("ascii")

    css = css_path.read_text(encoding="utf-8")
    pattern = re.compile(r"(background-image:\s*url\(['\"]?)data:image/png;base64,[^'\")]+(['\"]?\))")
    if len(pattern.findall(css)) != 1:
        sys.exit("expected exactly one embedded branding PNG in microsoft auth.css")
    css = pattern.sub(lambda m: m.group(1) + data_uri + m.group(2), css, count=1)
    css_path.write_text(css, encoding="utf-8")

    html = html_path.read_text(encoding="utf-8")
    old_link = '<a class="branding" href="https://code.visualstudio.com/">\n\t\tVisual Studio Code\n\t</a>'
    if html.count(old_link) != 1:
        sys.exit("expected exactly one Visual Studio Code branding link in microsoft index.html")
    html = html.replace(old_link, '<div class="branding">Syntaxa</div>', 1)
    html_path.write_text(html, encoding="utf-8")
    print("  replaced embedded VSCode mark and brand text in microsoft-authentication/media")


if __name__ == "__main__":
    main()
