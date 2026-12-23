#!/usr/bin/env python3
"""Replace the chat "while working" VSCode ribbon with a static Syntaxa glyph.

Upstream's ChatWorkingProgressLogo in workbench.js embeds three SVG paths
(`Zmn`, the VSCode ribbon) filled with a theme-dependent colour and revealed by
a looping draw animation while Copilot or an agent is working.

The replacement keeps the element and its theme colour, but shows a plain static
Syntaxa glyph with no animation at all: an SVG mask built from
branding/auth/working-logo.png (white glyph on transparency) painted with
`currentColor`, so it follows the active theme. Forced to animation "off" so no
draw loop or clip sweep ever runs.

    python3 scripts/patch-working-logo.py <workbench.js> <working-logo.png>
"""

import base64
import pathlib
import re
import sys


def replace_once(text, old, new, label):
    count = text.count(old)
    if count != 1:
        sys.exit(f"expected exactly one {label} in workbench.js, found {count}")
    return text.replace(old, new, 1)


def main():
    if len(sys.argv) != 3:
        sys.exit("usage: patch-working-logo.py <workbench.js> <working-logo.png>")
    js_path = pathlib.Path(sys.argv[1])
    png_path = pathlib.Path(sys.argv[2])
    if not js_path.is_file():
        sys.exit(f"workbench.js not found: {js_path}")
    if not png_path.is_file():
        sys.exit(f"working-logo.png not found: {png_path}")

    text = js_path.read_text(encoding="utf-8")
    data_uri = "data:image/png;base64," + base64.b64encode(png_path.read_bytes()).decode("ascii")

    # 1. Swap the VSCode ribbon path array for our transparent white glyph.
    pattern = re.compile(r'var Zmn=\["M87\.0275.*?"\],M_r=0;', re.DOTALL)
    if len(pattern.findall(text)) != 1:
        sys.exit("expected exactly one upstream VSCode ribbon path array (Zmn) in workbench.js")
    text = pattern.sub(lambda _: f'var Zmn="{data_uri}",M_r=0;', text, count=1)

    # 2. The static face: paint a currentColor rectangle through our glyph mask.
    old_face = (
        'E(this.domNode,_("span.chat-working-logo-face")).appendChild('
        '_.SVG("svg",{viewBox:"6 6 84 84",width:"100%",height:"100%",focusable:"false"},'
        '...Zmn.map(a=>_.SVG("path",{d:a,fill:"currentColor"}))));'
    )
    new_face = (
        'this.logoMaskId="syntaxa-working-logo-"+(++M_r);'
        'E(this.domNode,_("span.chat-working-logo-face")).appendChild('
        '_.SVG("svg",{viewBox:"6 6 84 84",width:"100%",height:"100%",focusable:"false"},'
        '_.SVG("defs",_.SVG("mask",{id:this.logoMaskId,x:"6",y:"6",width:"84",height:"84",'
        'maskUnits:"userSpaceOnUse","mask-type":"alpha"},'
        '_.SVG("image",{href:Zmn,x:"6",y:"6",width:"84",height:"84"}))),'
        '_.SVG("rect",{x:"6",y:"6",width:"84",height:"84",fill:"currentColor",'
        'mask:"url(#"+this.logoMaskId+")"})));'
    )
    text = replace_once(text, old_face, new_face, "chat-working-logo-face builder")

    # 3. No animation: force "off" so the draw container is never created, and
    #    neutralise the draw artwork and frame renderer.
    text = replace_once(
        text,
        'setAnimation(e){let t=e==="drawMonochromeNoIcon",i=opi(e);',
        'setAnimation(e){e="off";let t=!1,i=!1;',
        "setAnimation()",
    )
    start = text.find('ensureDrawArtwork(){')
    end = text.find('restartDrawAnimation(){', start)
    if start < 0 or end < 0:
        sys.exit("could not locate ensureDrawArtwork() in workbench.js")
    text = text[:start] + 'ensureDrawArtwork(){}' + text[end:]

    old_frame = (
        'renderDrawFrame(e){if(!this.drawPaths)return;'
        'let t=Jmn(e);'
        'if(this.domNode.classList.toggle("chat-working-logo-draw-assembled",t.assembled),'
        '!t.assembled)for(let i of N4e){let n=t.paths[i];'
        'this.drawPathData?.get(i)!==n&&(this.drawPaths.get(i)?.setAttribute("d",n),'
        'this.drawPathData?.set(i,n))}}'
    )
    text = replace_once(text, old_frame, 'renderDrawFrame(e){}', "renderDrawFrame()")

    # Neither the ribbon path nor the old band geometry may remain user-visible.
    if "M87.0275" in text or "69.7198" in text:
        sys.exit("upstream VSCode ribbon path still present after replacement")
    if "syntaxa-working-logo-" not in text:
        sys.exit("Syntaxa working-logo marker missing after replacement")

    # A single mistyped quote in the generated SVG builder is enough to make
    # workbench.js fail to parse, which leaves the workbench startup fallback
    # ("The editor failed to load") on screen instead of the editor. Check the
    # delimiters of the class we touched before letting the build continue.
    start = text.find("var Kro=class extends x")
    end = text.find(",O4e=class extends Kro", start)
    if start < 0 or end < 0:
        sys.exit("could not locate ChatWorkingProgressLogo class after replacement")
    stack, quote, escaped = [], None, False
    for ch in text[start:end]:
        if quote:
            if escaped:
                escaped = False
            elif ch == "\\":
                escaped = True
            elif ch == quote:
                quote = None
            continue
        if ch in "\"'`":
            quote = ch
        elif ch in "([{":
            stack.append(ch)
        elif ch in ")]}":
            if not stack or "([{".index(stack.pop()) != ")]}".index(ch):
                sys.exit("unbalanced delimiters in patched ChatWorkingProgressLogo class")
    if stack or quote:
        sys.exit("unclosed delimiter in patched ChatWorkingProgressLogo class")

    js_path.write_text(text, encoding="utf-8")
    print(f"  replaced ChatWorkingProgressLogo with static Syntaxa glyph in {js_path}")
    print(f"  glyph mask: {data_uri[:48]}... ({len(data_uri)} chars)")


if __name__ == "__main__":
    main()
