"""Aria, Locked

make.fun entry for u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631.
Writes the entry text to entry.txt in MAKEFUN_OUTPUT_DIR (or /output).
"""

import os

TEXT = 'Aria (28, East Asian) – oval face, wide‑set almond eyes, thin arched brows, small button nose, full lips, subtle cheek freckles, side‑swept jet hair; Style: hyper‑realistic 4k digital painting, muted teal‑gray palette, soft‑brush texture; Light: overcast diffused key from left, cool rim 5600K, fill 30% soft; Prompt: “{scene} – Aria {pose} wearing {wardrobe}, beside {secondary}, shot with {camera} in {style} under {light}”; Scenes: (a) Rain‑slick alley, Aria leans against graffiti wall, secondary: street vendor offers umbrella; (b) Neon‑lit rooftop, Aria stands with wind‑tossed coat, secondary: hovering drone captures her; (c) Quiet library, Aria reads ancient tome under a desk lamp, secondary: cat curls at her feet; Checklist – Face: eye shape, brow arch, nose width, lip fullness, hairline; Light: left key, cool rim, fill 30%; Style: teal‑gray, soft brush, ≥4k; Drift: no extra freckles, hair color unchanged, lighting consistent.'


def main() -> None:
    # Gate self-check: fail loudly rather than emit an invalid entry.
    assert 1 <= len(TEXT) <= 1000, len(TEXT)
    # Empty string must fall back too: makedirs("") would raise.
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    # newline="" keeps the bytes identical on every platform; no trailing
    # newline, so the output is exactly the 942-character entry text.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
