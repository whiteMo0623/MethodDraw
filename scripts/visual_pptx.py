"""Place the library's solid-color scenes as native groups on a python-pptx slide."""
from math import atan2, cos, sin
import re

from selection_edit import check_bounds, number, validate_scene
from visuals import load_visual


def add_visual(slide, visual, *, left, top, width, prefix=None):
    """Add one named group. Supply an asset stem or scene and python-pptx lengths (e.g. Mm).

    Positions describe the scene view box. The returned group hugs its actual shapes.
    The caller controls the scientific caption and notes of the destination slide.
    """
    from pptx.dml.color import RGBColor
    from pptx.enum.dml import MSO_LINE_DASH_STYLE as Dash
    from pptx.enum.shapes import MSO_SHAPE as Shape
    from pptx.enum.text import MSO_ANCHOR, MSO_AUTO_SIZE, PP_ALIGN
    from pptx.util import Emu

    scene = load_visual(visual) if isinstance(visual, str) else visual
    items = validate_scene(scene)
    if not items or number(width, 'width') <= 0:
        raise ValueError('Expected nonempty visual and positive width')
    number(left, 'left')
    number(top, 'top')
    name = prefix or scene['id']
    shapes = slide.shapes
    if any(s.name == name for s in shapes):
        raise ValueError('Use a different prefix for each group on a slide')
    for o in items.values():
        check_bounds(o, scene['width'], scene['height'])
        if o['type']=='image' or any(not re.fullmatch(r'none|#[a-fA-F0-9]{6}', str(o.get(k,'none')))
                                     for k in ('fill','stroke')):
            raise ValueError('Use export_components.mjs for pictures, transparency and gradients')
    scale = width/scene['width']
    made = []

    def length(v):
        return Emu(round(scale*v))

    def paint(fill, color):
        if color == 'none':
            fill.background()
        else:
            fill.solid()
            fill.fore_color.rgb = RGBColor.from_string(color[1:])

    def styled(s, o):
        s.name = name+'.'+o['id']
        # Some Impress builds still use theme effectRef with an empty effectLst.
        # All fills, strokes and type are explicit, so avoid imported theme effects.
        for style in s._element.xpath('./p:style'):
            s._element.remove(style)
        paint(s.fill, o.get('fill','none'))
        if o.get('strokeWidth',0)>0 and o.get('stroke','none')!='none':
            paint(s.line.fill, o['stroke'])
            s.line.width = max(1, length(o['strokeWidth']))
            if o.get('dotted') or o.get('dashed'):
                s.line.dash_style = Dash.ROUND_DOT if o.get('dotted') else Dash.DASH
        else:
            s.line.fill.background()
        made.append(s)

    def path(points, obj):
        # FreeformBuilder rounds local coordinates. Keep sub-pixel data in EMUs.
        pts = [(length(x), length(y)) for x,y in points]
        builder = shapes.build_freeform(*pts[0])
        builder.add_line_segments(pts[1:], close=obj.get('closed', False))
        styled(builder.convert_to_shape(left, top), obj)

    for o in items.values():
        kind=o['type']
        if kind=='polyline':
            path(o['points'], o)
            if o.get('endArrow') and o['id']+'--arrow' not in items:
                (u,v),(x,y)=o['points'][-2:]
                theta=atan2(y-v,x-u)
                size=o.get('arrowLength',10+o['strokeWidth'])
                dx,dy=size*cos(theta),size*sin(theta)
                path([(x,y),(x-dx+.43*dy,y-dy-.43*dx),(x-dx-.43*dy,y-dy+.43*dx)],
                     dict(id=o['id']+'--arrow', fill=o['stroke'], closed=True))
            continue
        pos=(left+length(o['x']), top+length(o['y']), length(o['width']), length(o['height']))
        if kind=='text':
            s=shapes.add_textbox(*pos)
            styled(s,dict(id=o['id']))
            tf=s.text_frame
            tf.auto_size=MSO_AUTO_SIZE.NONE
            tf.word_wrap=False
            tf.margin_left=tf.margin_right=tf.margin_top=tf.margin_bottom=0
            tf.vertical_anchor=MSO_ANCHOR.MIDDLE
            p=tf.paragraphs[0]
            p.alignment=PP_ALIGN.CENTER if o.get('align')=='center' else PP_ALIGN.LEFT
            run=p.add_run()
            run.text=o['text']
            font=run.font
            font.name=o['fontFamily']
            font.size=max(12700,length(o['fontSize']))
            font.bold=o.get('bold', False)
            font.italic=o.get('italic', False)
            font.color.rgb=RGBColor.from_string(o['fill'][1:])
        else:
            typ=Shape.OVAL if kind=='ellipse' else Shape.ROUNDED_RECTANGLE if o.get('radius') else Shape.RECTANGLE
            s=shapes.add_shape(typ, *pos)
            if typ==Shape.ROUNDED_RECTANGLE:
                s.adjustments[0]=min(.5,o['radius']/min(o['width'],o['height']))
            styled(s,o)
    group=shapes.add_group_shape(made)
    group.name=name
    return group
