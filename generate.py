#!/usr/bin/env python3
"""Recreate the gallery images with Seedream 5.5. Prints the planned cost unless --run is given."""
import argparse
import base64
import json
import os
import struct
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

ENDPOINT = "https://modeltunnel.ai/v1/images/generations"
MODEL = "dola-seedream-5-5-261028"
# USD per image, checked 2026-12-24. Current prices may differ.
PRICES = {"1K": 0.015, "1.5K": 0.015, "2048x2048": 0.02625, "2880x2880": 0.05925}
REFERENCE_PRICE = 0.006
TEAPOT = "a matte sage-green ceramic teapot with a round body, short spout and a pale bamboo handle"
KEEP = "Keep the teapot from the reference image exactly the same in shape, color and handle. Change only the scene: "
SCENES = {
    "studio": f"Studio product photograph of {TEAPOT}, on pale travertine stone, soft window light from the left, clean beige backdrop, no text, no logo",
    "watercolor": f"Loose watercolor illustration of {TEAPOT} on white paper, visible brush strokes, no text",
    "text-en": 'Minimal poster, deep green background, large cream lettering that reads exactly "WINTER TEA", small line below that reads "Dec 24 to Jan 6", a simple teapot line drawing',
}
REFERENCE_SCENES = {
    "ref-cafe": KEEP + "a wooden cafe table on a rainy evening, warm lamp light",
    "ref-snow": KEEP + "a snowy windowsill at dawn, cool blue light",
}


def png_size(data: bytes) -> str:
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        return "unknown (not a PNG)"
    return "{}x{}".format(*struct.unpack(">II", data[16:24]))


def generate(key: str, prompt: str, size: str, reference: Path | None) -> bytes:
    body = {"model": MODEL, "prompt": prompt, "size": size, "n": 1, "response_format": "b64_json"}
    if reference:
        body["image"] = "data:image/png;base64," + base64.b64encode(reference.read_bytes()).decode()
    request = urllib.request.Request(
        ENDPOINT,
        data=json.dumps(body).encode(),
        headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json", "User-Agent": "prompt-gallery/1.0"},
    )
    with urllib.request.urlopen(request, timeout=300) as response:
        return base64.b64decode(json.load(response)["data"][0]["b64_json"])


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--run", action="store_true", help="send the requests (costs money)")
    parser.add_argument("--size", choices=PRICES, default="1.5K")
    parser.add_argument("--only", nargs="*", help="scene names to generate")
    parser.add_argument("--out", type=Path, default=Path("out"))
    args = parser.parse_args()

    everything = {**SCENES, **REFERENCE_SCENES}
    names = [n for n in everything if not args.only or n in args.only]
    needs_studio = any(n in REFERENCE_SCENES for n in names) and not (args.out / "studio.png").exists()
    if needs_studio and "studio" not in names:
        names.insert(0, "studio")
    cost = sum(PRICES[args.size] + (REFERENCE_PRICE if n in REFERENCE_SCENES else 0) for n in names)
    print(f"{len(names)} images at {args.size}: about ${cost:.3f}")
    if not args.run:
        print("Nothing sent. Add --run to generate.")
        return 0

    key = os.environ.get("MODELTUNNEL_API_KEY")
    if not key:
        print("Set MODELTUNNEL_API_KEY first.", file=sys.stderr)
        return 2
    args.out.mkdir(parents=True, exist_ok=True)
    for name in names:
        reference = args.out / "studio.png" if name in REFERENCE_SCENES else None
        started = time.monotonic()
        try:
            data = generate(key, everything[name], args.size, reference)
        except urllib.error.HTTPError as error:
            print(f"{name}: HTTP {error.code}, stopping", file=sys.stderr)
            return 1
        (args.out / f"{name}.png").write_bytes(data)
        print(f"{name}: requested {args.size}, returned {png_size(data)}, {time.monotonic() - started:.1f} s")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
