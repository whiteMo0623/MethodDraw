"""Rebuild the mechanism examples and copyable native groups in a new directory."""
import argparse
import json
from pathlib import Path

from build_components import render_svg
from mechanisms import RECIPES
from selection_edit import validate_scene, check_bounds
from visuals import BLUE, INK, MUTED, LINE, Canvas

SECTIONS = ('Spatial features', 'Selection and aggregation', 'Fusion and objectives',
            'Time and reconstruction', 'Structure and state')


def export_book(scenes, target):
    from pptx import Presentation
    from pptx.util import Mm
    from visual_pptx import add_visual

    prs = Presentation()
    prs.slide_width, prs.slide_height = Mm(180), Mm(111)
    prs.core_properties.title = 'MethodDraw · Editable visual library'
    prs.core_properties.author = 'MethodDraw'
    unit = prs.slide_width / 900
    for p, title in enumerate(SECTIONS):
        slide = prs.slides.add_slide(prs.slide_layouts[6])
        base = Canvas('guide', 900, 555)
        base.label('title', 235, 25, title, 21, INK, bold=True, width=434)['align']='left'
        base.label('index', 789, 25, f'MethodDraw    /    {p+1:02d}', 16, MUTED)
        base.path('rule', [(18,49),(882,49)], LINE, 1)
        base.path('column', [(450,63),(450,538)], LINE, .8)
        base.path('row', [(18,304),(882,304)], LINE, .8)
        notes = ['Each illustration is a native group. Copy a group, adapt its data and replace its notation.']
        for j, scene in enumerate(scenes[p*4:p*4+4]):
            x, y = 25+(j%2)*450, 105+(j//2)*245
            idx = p*4+j+1
            base.label(f'id{j}', x+9, y-26, f'{idx:02d}', 14, BLUE, bold=True)
            base.label(f'name{j}', x+200, y-26, scene['id'], 17, INK, width=335, bold=True)['align']='left'
            add_visual(slide, scene, left=round(unit*x), top=round(unit*y), width=round(unit*400))
            notes.extend([scene['id'], *scene['scientific_notes']])
        add_visual(slide, base.scene, left=0, top=0, width=prs.slide_width)
        slide.notes_slide.notes_text_frame.text='\n'.join(notes)
    with target.open('xb') as f:
        prs.save(f)


def build(dest):
    dest.mkdir(exist_ok=False, parents=True)
    scenes=[]
    for fn in RECIPES:
        scene=fn()
        for o in validate_scene(scene).values():
            check_bounds(o, scene['width'], scene['height'])
        key=scene['id']
        (dest / (key+'.scene.json')).write_text(json.dumps(scene,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
        (dest / (key+'.svg')).write_text(render_svg(scene)+'\n',encoding='utf-8')
        scenes.append(scene)
    export_book(scenes, dest/'visual-library.pptx')


if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument('--output-dir', type=Path, required=True, help='Use a new build folder under back_up/')
    args=cli.parse_args()
    build(args.output_dir)
