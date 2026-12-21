#!/usr/bin/env python3
"""Export an editable scene as SVG."""
import argparse
import base64
import hashlib
import html
import json
import math
import re
from pathlib import Path

def validate_image_source(obj):
    """Accept only self-contained PNG/JPEG bytes; never resolve paths or URLs."""
    match = re.fullmatch(r'data:(image/(?:png|jpeg));base64,([A-Za-z0-9+/]+={0,2})', obj.get('src', ''))
    if not match:
        raise ValueError('Image src must be an embedded PNG/JPEG data URI')
    try:
        data = base64.b64decode(match[2], validate=True)
    except ValueError as exc:
        raise ValueError('Invalid image base64') from exc
    if base64.b64encode(data).decode() != match[2] or not (
        data.startswith(b'\x89PNG\r\n\x1a\n') if match[1] == 'image/png'
        else data.startswith(b'\xff\xd8') and data.endswith(b'\xff\xd9')):
        raise ValueError('Invalid image bytes')
    if 'src_sha256' in obj and obj['src_sha256'] != hashlib.sha256(data).hexdigest():
        raise ValueError('Image source hash mismatch')
    if obj.get('fit', 'contain') != 'contain':
        raise ValueError('Image fit must preserve the complete source')
    return data

def validate_paper_width(value):
    try:
        width_mm = float(value)
    except (TypeError, ValueError, OverflowError):
        raise ValueError('Paper width must be a positive finite number in mm') from None
    if isinstance(value, bool) or not math.isfinite(width_mm) or width_mm <= 0:
        raise ValueError('Paper width must be a positive finite number in mm')
    return width_mm


def render_svg(scene, *, paper_width_mm=None):
    """Render one schema-v1 scene. Returned SVG preserves IDs and editable text."""
    esc = lambda x: html.escape(str(x), quote=True)

    def color_attrs(name, value):
        # Separate alpha for SVG 1.1 readers that cannot parse CSS rgba().
        match = re.fullmatch(r'rgba\(\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d*\.?\d+)\s*\)', str(value), re.I)
        if match:
            r, g, b = map(int, match.groups()[:3]); alpha = float(match.group(4))
            if max(r, g, b) > 255 or not 0 <= alpha <= 1:
                raise ValueError(f'Invalid RGBA color: {value}')
            opacity = 'stop-opacity' if name == 'stop-color' else f'{name}-opacity'
            return f'{name}="#{r:02X}{g:02X}{b:02X}" {opacity}="{alpha:g}"'
        return f'{name}="{esc(value)}"'

    object_ids = {o['id'] for o in scene['objects']}
    used_ids = set(object_ids)
    gradients = []

    def paint_attrs(name, value):
        if not isinstance(value, dict):
            return color_attrs(name, value)
        if value.get('type') != 'gradient' or value.get('gradientKind') != 'linear':
            raise ValueError('SVG export supports linear gradient paints')
        index = len(gradients) + 1
        while f'astra-gradient-{index}' in used_ids:
            index += 1
        gradient_id = f'astra-gradient-{index}'
        used_ids.add(gradient_id)
        angle = math.radians(value.get('angleDeg', 0))
        dx, dy = math.cos(angle) / 2, math.sin(angle) / 2
        stops = []
        for stop in value['stops']:
            offset = stop['offset'] / 1000
            if not 0 <= offset <= 100:
                raise ValueError('Gradient stop offsets must be between 0 and 100000')
            stops.append(f'<stop offset="{offset:g}%" {color_attrs("stop-color", stop["color"])}/>')
        gradients.append(
            f'<linearGradient id="{gradient_id}" x1="{0.5-dx:.9g}" y1="{0.5-dy:.9g}" '
            f'x2="{0.5+dx:.9g}" y2="{0.5+dy:.9g}">{"".join(stops)}</linearGradient>'
        )
        return f'{name}="url(#{gradient_id})"'

    width, height = scene['width'], scene['height']
    svg_width, svg_height = width, height
    if paper_width_mm is not None:
        if not all(type(size) in (int, float) and 0 < size < math.inf for size in (width, height)):
            raise ValueError('Use positive finite scene dimensions for a paper-sized render')
        width_mm = validate_paper_width(paper_width_mm)
        height_mm = width_mm * (height / width)
        if not 0 < height_mm < math.inf:
            raise ValueError('Scaled paper height must be positive and finite')
        svg_width, svg_height = f'{width_mm:.12g}mm', f'{height_mm:.12g}mm'
    lines = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{svg_width}" height="{svg_height}" viewBox="0 0 {width} {height}">', '<rect width="100%" height="100%" fill="white"/>']
    for o in scene['objects']:
        attrs = f'id="{esc(o["id"])}" data-role="{esc(o["role"])}"'
        t = o['type']
        if t == 'image':
            validate_image_source(o)
            metadata = esc(json.dumps({k:o[k] for k in ('src_sha256','provenance') if k in o},ensure_ascii=False))
            lines.append(f'<image {attrs} x="{o["x"]}" y="{o["y"]}" width="{o["width"]}" height="{o["height"]}" href="{esc(o["src"])}" preserveAspectRatio="xMidYMid meet"><title>{esc(o.get("alt",o["id"]))}</title><metadata>{metadata}</metadata></image>')
        elif t == 'text':
            baseline = o['y'] + o['height']/2
            centered = o.get('align') == 'center'
            text_x = o['x'] + o['width']/2 if centered else o['x']
            anchor = ' text-anchor="middle"' if centered else ''
            # Some SVG readers lack U+209C fallback in Comic/Times. Preserve
            # editable mathematical text with an explicit subscript span.
            text_markup = esc(o['text']).replace('ₜ', '<tspan font-size="70%" baseline-shift="sub">t</tspan>')
            lines.append(f'<text xml:space="preserve" {attrs}{anchor} x="{text_x}" y="{baseline}" dominant-baseline="central" font-family="{esc(o["fontFamily"])}" font-size="{o["fontSize"]}" font-weight="{700 if o.get("bold") else 400}" font-style="{"italic" if o.get("italic") else "normal"}" {paint_attrs("fill",o["fill"])}>{text_markup}</text>')
        elif t in ('rect', 'ellipse'):
            geo = (f'x="{o["x"]}" y="{o["y"]}" width="{o["width"]}" height="{o["height"]}" rx="{o.get("radius",0)}"' if t == 'rect' else f'cx="{o["x"]+o["width"]/2}" cy="{o["y"]+o["height"]/2}" rx="{o["width"]/2}" ry="{o["height"]/2}"')
            dash = ' stroke-dasharray="1 6" stroke-linecap="round"' if o.get('dotted') else (' stroke-dasharray="8 7"' if o.get('dashed') else '')
            lines.append(f'<{t} {attrs} {geo} {paint_attrs("fill",o["fill"])} {paint_attrs("stroke",o["stroke"])} stroke-width="{o["strokeWidth"]}"{dash}/>')
        elif t == 'polyline':
            points = o['points']
            tag = 'polygon' if o.get('closed') else 'polyline'
            dash = ' stroke-dasharray="1 6"' if o.get('dotted') else (' stroke-dasharray="8 7"' if o.get('dashed') else '')
            lines.append(f'<{tag} {attrs} points="'+ ' '.join(f'{x:.3f},{y:.3f}' for x,y in points)+f'" {paint_attrs("fill",o.get("fill","none"))} {paint_attrs("stroke",o["stroke"])} stroke-width="{o["strokeWidth"]}" stroke-linecap="round" stroke-linejoin="round"{dash}/>')
            if o.get('endArrow') and o['id']+'--arrow' not in object_ids:
                a,b=points[-2:]; angle=math.atan2(b[1]-a[1],b[0]-a[0]); length=o.get('arrowLength',10+o['strokeWidth']); wing=length*.43
                q=[b,[b[0]-length*math.cos(angle)+wing*math.sin(angle),b[1]-length*math.sin(angle)-wing*math.cos(angle)],[b[0]-length*math.cos(angle)-wing*math.sin(angle),b[1]-length*math.sin(angle)+wing*math.cos(angle)]]
                lines.append(f'<polygon id="{esc(o["id"])}--arrow" points="'+ ' '.join(f'{x:.3f},{y:.3f}' for x,y in q)+f'" {paint_attrs("fill",o["stroke"])}/>')
    if gradients:
        lines.insert(1, '<defs>' + ''.join(gradients) + '</defs>')
    return '\n'.join(lines+['</svg>'])

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--scene', type=Path, required=True)
    parser.add_argument('--output', type=Path)
    parser.add_argument('--paper-width-mm', type=float,
                        help='Set the physical SVG width and report the smallest scene label in points')
    args = parser.parse_args()

    scene = json.loads(args.scene.read_text(encoding='utf-8'))
    dest = args.output or args.scene.with_suffix('.svg')
    if dest.suffix.lower() != '.svg':
        parser.error('--output must end in .svg')
    if dest.exists() or dest.is_symlink():
        parser.error(f'Refusing to overwrite existing output: {dest}')
    try:
        svg = render_svg(scene, paper_width_mm=args.paper_width_mm)
    except ValueError as error:
        parser.error(str(error))

    dest.parent.mkdir(parents=True, exist_ok=True)
    with dest.open('x', encoding='utf-8') as output:
        output.write(svg)
    if args.paper_width_mm is not None:
        summary = {'paper_width_mm': args.paper_width_mm}
        smallest = min((obj for obj in scene['objects'] if obj['type'] == 'text'),
                       key=lambda obj: obj['fontSize'], default=None)
        if smallest is not None:
            scale = args.paper_width_mm / scene['width'] * 72 / 25.4
            summary.update(smallest_label_id=smallest['id'],
                           smallest_label_pt=round(smallest['fontSize'] * scale, 2))
        print(json.dumps(summary, ensure_ascii=False))


if __name__ == '__main__':
    main()
