#!/usr/bin/env python3
"""Place an editable component into a new copy of a scene."""

import argparse
from copy import deepcopy
import json
import os
from pathlib import Path
import re
from tempfile import TemporaryDirectory

from selection_edit import EditError, check_bounds, number, parse_json, validate_scene


def transform_object(original, x, y, scale):
    """Scale a copy, including both explicit and automatically sized arrowheads."""
    obj = deepcopy(original)
    if obj["type"] == "polyline":
        if obj.get("endArrow"):
            obj["arrowLength"] = obj.get("arrowLength", 10 + obj.get("strokeWidth", 0)) * scale
        obj["points"] = [[x + px * scale, y + py * scale] for px, py in obj["points"]]
    else:
        obj["x"] = x + obj["x"] * scale
        obj["y"] = y + obj["y"] * scale
    for field in ("width", "height", "fontSize", "strokeWidth", "radius"):
        if field in obj:
            obj[field] *= scale
    return obj


def place_component(scene, component, prefix, x, y, width):
    existing = validate_scene(scene)
    originals = validate_scene(component)
    if not re.fullmatch(r"[a-zA-Z0-9][a-zA-Z0-9_-]*", prefix):
        raise EditError("Prefix must contain letters, digits, hyphens, or underscores")
    if not originals:
        raise EditError("Component has no objects")

    x, y = number(x, "x"), number(y, "y")
    scale = number(width, "placement width") / component["width"]
    if scale <= 0:
        raise EditError("Placement width must be positive")
    placed_height = scale * component["height"]
    if x < 0 or y < 0 or x + width > scene["width"] or y + placed_height > scene["height"]:
        raise EditError("Component placement would go outside the destination canvas")

    names = {ident: f"{prefix}.{ident}" for ident in originals}
    if existing.keys() & names.values():
        raise EditError("Object IDs already exist for this prefix")
    result = deepcopy(scene)
    for original in originals.values():
        obj = transform_object(original, x, y, scale)
        obj["id"] = names[obj["id"]]
        group = obj.get("group")
        obj["group"] = f"{prefix}.{group}" if group else prefix
        if obj["type"] == "polyline":
            for endpoint in ("source", "target"):
                if endpoint in obj:
                    obj[endpoint] = names[obj[endpoint]]
        check_bounds(obj, scene["width"], scene["height"])
        result["objects"].append(obj)
    for note in component.get("scientific_notes", []):
        result.setdefault("scientific_notes", []).append(f"{prefix} · {note}")
    validate_scene(result)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--scene", type=Path, required=True, help="Destination scene to copy")
    parser.add_argument("--component", type=Path, required=True, help="Component scene JSON")
    parser.add_argument("--prefix", required=True, help="Namespace for the placed objects")
    parser.add_argument("--x", type=float, required=True)
    parser.add_argument("--y", type=float, required=True)
    parser.add_argument("--width", type=float, required=True, help="Placed width in scene coordinates")
    parser.add_argument("--output", type=Path, required=True, help="Path to a new scene")
    args = parser.parse_args()
    try:
        scene = parse_json(args.scene.read_bytes())
        component = parse_json(args.component.read_bytes())
        result = place_component(scene, component, args.prefix, args.x, args.y, args.width)
        payload = json.dumps(result, ensure_ascii=False, indent=2, allow_nan=False) + "\n"
        args.output.parent.mkdir(parents=True, exist_ok=True)
        with TemporaryDirectory(dir=args.output.parent, prefix=".component-") as directory:
            draft = Path(directory) / args.output.name
            draft.write_text(payload, encoding="utf-8")
            os.link(draft, args.output)
    except (ValueError, OSError) as error:
        parser.exit(2, f"Error: {error}\n")


if __name__ == "__main__":
    main()
