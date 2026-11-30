"""Build a reproducible private review packet from converted YOLO labels."""
import argparse
import csv
import hashlib
import json
import random
from pathlib import Path

from PIL import Image, ImageDraw

CLASSES = ("cardboard", "metal", "rigid_plastic", "soft_plastic")
EXTENSIONS = {".jpg", ".jpeg", ".png", ".bmp", ".webp"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--images", type=Path, required=True)
    parser.add_argument("--labels", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--task", choices=["boxes", "masks"], required=True)
    parser.add_argument("--count", type=int, default=20)
    parser.add_argument("--seed", type=int, default=42)
    args = parser.parse_args()
    if not args.images.is_dir() or not args.labels.is_dir():
        parser.error("Supply both converted images and labels directories.")
    population = sorted(p.relative_to(args.images).as_posix()
                        for p in args.images.rglob("*") if p.suffix.lower() in EXTENSIONS and p.is_file())
    if not 1 <= args.count <= len(population):
        parser.error(f"Requested sample outside population of {len(population)} images.")
    ids = [Path(p).with_suffix(".txt").as_posix() for p in population]
    if len(set(ids)) != len(ids):
        parser.error("Image names collide after mapping to YOLO label names.")
    selected = random.Random(args.seed).sample(population, args.count)
    args.out.mkdir(parents=True)
    rows = []
    for index, name in enumerate(selected, 1):
        image_path = args.images / name
        labels = args.labels / Path(name).with_suffix(".txt")
        with Image.open(image_path) as source:
            raw = source.convert("RGB")
        marked = raw.copy()
        draw = ImageDraw.Draw(marked)
        width, height = raw.size
        label_lines = labels.read_text().splitlines() if labels.is_file() else []
        objects = 0
        issues = [] if labels.is_file() else ["missing label file"]
        for line_number, line in enumerate(label_lines, 1):
            if not line.strip():
                continue
            try:
                cls, *fields = line.split()
                category = int(cls)
                coords = [float(x) for x in fields]
                if not 0 <= category < len(CLASSES) or not all(0 <= x <= 1 for x in coords):
                    raise ValueError("invalid class or normalized coordinate")
                if args.task == "boxes":
                    x, y, w, h = coords
                    corners = (x-w/2, y-h/2, x+w/2, y+h/2)
                    if min(corners) < -1e-5 or max(corners) > 1+1e-5 or min(w,h) <= 0:
                        raise ValueError("degenerate or out-of-image box")
                    draw.rectangle(tuple(round(v * d) for v,d in zip(corners,(width,height)*2)),
                                   outline="yellow", width=3)
                    anchor = (round(corners[0]*width), round(corners[1]*height))
                else:
                    if len(coords) < 6 or len(coords) % 2:
                        raise ValueError("invalid polygon")
                    points = [(round(x*width), round(y*height)) for x,y in zip(coords[::2],coords[1::2])]
                    if len(set(points)) < 3:
                        raise ValueError("degenerate polygon")
                    draw.line(points + points[:1], fill="yellow", width=3)
                    anchor = points[0]
                objects += 1
                draw.text(anchor, f"{line_number} {CLASSES[category]}", fill="white",
                          stroke_fill="black", stroke_width=2)
                rows.append([index,name,line_number,CLASSES[category],"","","","",""])
            except ValueError as error:
                issues.append(f"line {line_number}: {error}")
        raw.save(args.out / f"{index:02d}_original.png")
        marked.save(args.out / f"{index:02d}_overlay.png")
        rows.append([index,name,"IMAGE","",objects,"","", ""," | ".join(issues)])
    with (args.out / "review.csv").open("w", newline="", encoding="utf-8-sig") as stream:
        writer = csv.writer(stream)
        writer.writerow(["sample","image","label_line","class","valid_labels","verdict","reviewer","notes","structural_issues"])
        writer.writerows(rows)
    (args.out / "sample.json").write_text(json.dumps({
        "population_count": len(population), "seed": args.seed, "task": args.task,
        "population_sha256": hashlib.sha256("\n".join(population).encode()).hexdigest(),
        "selected": selected, "status": "awaiting visual review",
    }, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
