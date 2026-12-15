# Aria, Locked

A reusable AI-image character formula that keeps the same face across scenes:
fixed face/style/light locks, a fill-in prompt template, three worked scenes,
and a drift checklist.

## Run

```sh
python3 main.py
```

Writes `entry.txt` (942 characters, gate 1–1000) into `$MAKEFUN_OUTPUT_DIR`,
or `/output` when the variable is unset or empty. Output is deterministic:
UTF-8, no trailing newline, byte-identical across runs.

## Why this formula

Identity drift is the failure mode of reusable character prompts, so the
entry spends its budget on locks, not adjectives: face geometry (eye shape,
brow arch, nose, lips, freckles, hairline), one style lock (teal-gray palette,
soft brush, 4k), and one light lock (left overcast key, cool 5600K rim, 30%
fill) are stated once and then referenced by the template's `{style}` /
`{light}` slots, so scenes only vary pose, wardrobe, and secondary element.
The three scenes (alley, rooftop, library) prove the lock survives lighting
and setting changes, and the closing checklist turns "same face" into
verifiable items, including explicit drift bans (no extra freckles, hair
color unchanged).

[![make.fun · u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631.svg)](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631)
[![rank](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/eager-otter-56/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631)
[![reward](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/eager-otter-56/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631)
