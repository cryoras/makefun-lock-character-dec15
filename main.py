import os

# Mira's asymmetric bob, left star-clip and countable 3-freckle triangle are side-checkable drift alarms in every frame.
# The formula spends its 1000 characters on defaults a first-timer can copy verbatim: anchors, shot slots, voice numbers, QC order.
# Sound is locked before picture (dialogue-first, one TTS profile, dB levels) so lip-sync and voice never drift between scenes.

ENTRY = """MIRA9: copper bob long-L, teal star-clip L, 3-freckle△ R-cheek, amber eyes, mustard overalls/white tee/red boots, head:body1:3.5, #C85A2E/#0E7C7B/#E9A820.
1 REF-SHEET front/side/back/¾+smile/frown/surprise/shout, plain-bg; hero→face+body refs. LoRA/adapter 15-25imgs or refs/shot. Freeze seed/model/CFG/style exact.
2 SHOT=[anchors]+[action]+[set/prop]+[lens/move]+[light]+[style];NEG fingers,hair/outfit-swap,clip-flip,text,morph. 1action 3-5s; start=prev-end, match-cut, same screen-dir; wardrobe/props/bg locked; regen=1variable.
3 VOICE 1profile: girl9 bright slight-lisp 150wpm+2st, same TTS/clone. Dialogue-first ≤12w/shot,.3s gaps; lip-sync waveform/vowels, blink3-4s. Ambience-24dB music-18dB ducked; SFX contact/cuts.
4 QC reject drift(clip/freckles/palette/ratio); deflicker+temporal-denoise, inpaint hands/face; 12→24fps post-clean, 2x upscale-last; 1080x1920 H264 12-16Mbps AAC48k.
FIX drift→↑ref↓denoise; swap→anchors+NEG; lip→shorten/resync; flicker→lock seed/bg; mush→grain3%."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
