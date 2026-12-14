# Lock the Character, Lock the Look

[![make.fun](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-lock-the-character-lock-the-look-5384e976)
[![rank](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/cryoras/makefun-lock-character-dec15/rank.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-lock-the-character-lock-the-look-5384e976)
[![reward](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/cryoras/makefun-lock-character-dec15/reward.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-lock-the-character-lock-the-look-5384e976)

A tiny stdlib-only Python program that writes one reusable AI video formula (991 characters) for a short animated story. The formula locks an original character, Mira, across scenes, shots, expressions and poses: side-checkable identity anchors (asymmetric copper bob, left teal star-clip, countable 3-freckle triangle, fixed palette and proportions), a reference-sheet and LoRA/seed continuity routine, a slot-based shot prompt template with a negative prompt, one frozen voice profile with dialogue-first lip-sync and dB-levelled ambience/music/SFX, and a QC/finish order (drift rejection, deflicker, interpolation, upscale-last, export settings) plus a troubleshooting line.

## Run

```bash
python3 main.py
```

This creates `/output/` if needed and writes the formula to `/output/entry.txt` (UTF-8, formula plus a trailing newline, 992 characters total).

Built for make.fun.
