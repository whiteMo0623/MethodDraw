"""Small editable marks shared by the MethodDraw examples. All sizes in scene units."""
from math import isfinite
from pathlib import Path
import json
import re

INK = '#193349'
MUTED = '#526D80'
LINE = '#A9C2D2'
BLUE = '#276CA8'
TEAL = '#087E78'
ORANGE = '#C9521C'
GOLD = '#F8B451'
PLUM = '#7654AC'
WHITE = '#FFFFFF'
MIST = '#EFF5F9'
ROOT = Path(__file__).resolve().parents[1] / 'assets' / 'components'


def load_visual(name):
    """Read a bundled component by stem. A new copy is returned on each call."""
    if not re.fullmatch(r'[a-z0-9][a-z0-9-]*', name):
        raise ValueError('Expected the base name of a bundled component')
    return json.loads((ROOT / (name + '.scene.json')).read_text(encoding='utf-8'))


def mix(a, b, f):
    """Interpolate two opaque sRGB colors. Use the same domain for comparable marks."""
    if not 0 <= f <= 1:
        raise ValueError('Color weight must be in [0, 1]')
    return '#' + ''.join(f'{round(int(a[i:i+2],16)*(1-f) + int(b[i:i+2],16)*f):02X}'
                         for i in (1, 3, 5))


def tint(color, f):
    return mix(WHITE, color, f)


def _point(p):
    return [round(v, 4) for v in p]


class Canvas:
    """Compose a scene without imposing a grid, outer frame or title."""
    def __init__(self, name, width=400, height=180, note=None):
        self.scene = dict(schema_version=1, id=name, component=name, style='modern',
                          width=width, height=height, scientific_notes=[note] if note else [], objects=[])

    def _add(self, key, kind, role, **props):
        item = dict(id=key, type=kind, role=role, group=key.split('.')[0], **props)
        self.scene['objects'].append(item)
        return item

    def box(self, key, x, y, w, h, fill=WHITE, stroke='none', lw=0, r=0, role='data-mark'):
        return self._add(key, 'rect', role, x=x, y=y, width=w, height=h, fill=fill,
                         stroke=stroke, strokeWidth=lw, radius=r)

    def dot(self, key, x, y, r, fill, stroke='none', lw=0, role='data-mark'):
        return self._add(key, 'ellipse', role, x=x-r, y=y-r, width=r*2, height=r*2, fill=fill,
                         stroke=stroke, strokeWidth=lw)

    def path(self, key, points, color=INK, lw=1.7, *, head=0, dash=False, fill='none',
             closed=False, role='trace'):
        obj = self._add(key, 'polyline', role, points=[_point(p) for p in points],
                        stroke=color, strokeWidth=lw, fill=fill, closed=closed)
        if head:
            obj.update(endArrow=True, arrowLength=head)
        if dash:
            obj['dashed'] = True
        return obj

    def arrow(self, key, points, color=INK, lw=1.7, **kwargs):
        return self.path(key, points, color, lw, head=kwargs.pop('head', 7),
                         role=kwargs.pop('role', 'data-flow'), **kwargs)

    def link(self, key, source, start, target, end, via=(), **kwargs):
        """Connect actual object anchors. Interior bends remain caller-controlled."""
        from selection_edit import anchor
        items = {obj['id']:obj for obj in self.scene['objects']}
        path = [anchor(items[source], start), *via, anchor(items[target], end)]
        edge = self.arrow(key, path, **kwargs)
        edge.update(source=source, source_anchor=start, target=target, target_anchor=end)
        return edge

    def label(self, key, x, y, text, size=16, color=INK, *, bold=False, math=False, width=None):
        """Single centered, editable label. Explicit widths can protect long expressions."""
        text = str(text)
        w = width or min((min(x, self.scene['width']-x))*2,
                         max(size*1.3, len(text)*size*.81))
        return self._add(key, 'text', 'symbol' if math else 'label', x=x-w/2, y=y-size*.65,
                         width=w, height=size*1.3, fontFamily='Times New Roman' if math else 'Arial',
                         text=text, fontSize=size, fill=color, align='center', bold=bold, italic=math)

    def op(self, key, x, y, symbol, color=INK, r=11):
        """Native linework keeps signs legible with any installed font."""
        self.dot(key, x, y, r, WHITE, color, 1.6, 'operator')
        a = .54*r
        if symbol in ('+', '−'):
            self.path(key+'.bar', [(x-a,y),(x+a,y)], color, 1.8)
            if symbol == '+':
                self.path(key+'.stem', [(x,y-a),(x,y+a)], color, 1.8)
        elif symbol == '×':
            a *= .8
            for i, d in enumerate((-a, a)):
                self.path(f'{key}.arm{i}', [(x-a,y-d),(x+a,y+d)], color, 1.8)
        else:
            self.label(key+'.symbol', x, y, symbol, r*1.38, color, bold=True)

    def matrix(self, key, x, y, values, cell, color=BLUE, *, gap=1.4, missing=MIST):
        """Each cell is addressable. None is an excluded entry, values use [0, 1]."""
        if not values or not values[0] or any(len(row)!=len(values[0]) for row in values):
            raise ValueError('Expected a nonempty rectangular matrix')
        if not 0 <= gap < cell:
            raise ValueError('Expected gap smaller than cell size')
        for i, row in enumerate(values):
            for j, val in enumerate(row):
                if val is not None and not 0 <= val <= 1:
                    raise ValueError('Matrix values must be in [0, 1]')
                fill = missing if val is None else tint(color, .09+.91*val)
                item = self.box(f'{key}.r{i}.c{j}', x+j*cell+gap/2, y+i*cell+gap/2,
                                cell-gap, cell-gap, fill, role='masked' if val is None else 'cell')
                item.update(semantic_color=True, value=val)

    def stack(self, key, x, y, w, h, color=BLUE, *, count=3, step=4):
        """Staggered feature planes. x,y is the upper left of the full stack."""
        for i in range(count):
            self.box(f'{key}.plane{i}', x+(count-1-i)*step, y+i*step, w, h,
                     tint(color, .13+.19*(i+1)/count), color, 1.25, 1.5, 'feature-plane')

    def bars(self, key, x, y, w, h, values, color=BLUE, *, focus=(), accent=ORANGE):
        """Equal-width bins, common zero baseline, height measured in [0, 1]."""
        if not values or any(not 0 <= v <= 1 for v in values):
            raise ValueError('Expected normalized bar values')
        d = w/len(values)
        for j, v in enumerate(values):
            if v:
                self.box(f'{key}.b{j}', x+(j+.13)*d, y+h*(1-v), .74*d, h*v,
                         accent if j in focus else color, role='bar').update(value=v)
        self.path(key+'.axis', [(x,y+h),(x+w,y+h)], MUTED, 1.2, role='axis')

    def trace(self, key, x, y, w, h, values, color=BLUE, lw=2.2, dash=False):
        if len(values)<2 or any(not isfinite(v) or not 0<=v<=1 for v in values):
            raise ValueError('A trace needs two or more normalized samples')
        return self.path(key, [(x+i*w/(len(values)-1), y+(1-v)*h) for i,v in enumerate(values)],
                         color, lw, dash=dash)

    def chip(self, key, x, y, w, h, text, color=BLUE, size=16):
        self.box(key, x-w/2, y-h/2, w, h, tint(color,.1), color, 1.35, 5, 'module')
        self.label(key+'.label', x, y, text, size, color, width=w-2)
