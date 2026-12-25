"""Wraps a GitHub achievement picture in a small animated SVG: python tools/make_badge.py badge.png pull-shark "Pull Shark" """
import base64, io, sys
from pathlib import Path
from PIL import Image

source, name, label = sys.argv[1:]
image = Image.open(source).convert("RGBA").resize((192, 192), Image.LANCZOS)
buffer = io.BytesIO()
image.save(buffer, "PNG", optimize=True)
data = base64.b64encode(buffer.getvalue()).decode()
(Path(__file__).parent.parent / "assets" / f"badge-{name}.svg").write_text(
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 112 112" width="112" height="112" role="img" aria-label="{label}"><title>{label}</title>'
    '<style>@keyframes b{0%,100%{transform:translateY(3px) rotate(-5deg)}50%{transform:translateY(-3px) rotate(5deg)}}'
    '@keyframes r{0%{transform:scale(.86);opacity:.8}70%,100%{transform:scale(1.12);opacity:0}}'
    '.b,.r{transform-origin:56px 56px}.b{animation:b 4s ease-in-out infinite}.r{opacity:0;animation:r 4s ease-out infinite}'
    '@media (prefers-reduced-motion:reduce){*{animation:none!important}}</style>'
    '<circle class="r" cx="56" cy="56" r="48" fill="none" stroke="#3565b0" stroke-width="3"/>'
    f'<image class="b" x="8" y="8" width="96" height="96" href="data:image/png;base64,{data}"/></svg>\n')
