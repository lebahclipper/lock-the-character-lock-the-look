#!/usr/bin/env python3
"""Write the locked-character AI video formula entry.

Gate (RULES.txt): /output/entry.txt must be UTF-8 text of 1 to 1000
characters, not only white space.
"""

import os
from pathlib import Path

# Dense by design: the gate caps the entry at 1000 characters, so each
# line packs one pipeline stage with concrete, checkable defaults.
LINES = [
    "CHARACTER-LOCK (Pip,8yo fox courier)",
    "1 REF front/¾/side/back,neutral+6 expr,3 poses;anchors verbatim:"
    "round amber eyes,L-cheek star freckle,teal bob,orange scarf,cream "
    "tunic,satchel,3-head;#0E7C86/#F28C28/#FFF3D6.",
    "2 SHOT '[anchors]+[1 verb]+[CU/MS/WS,lens,move]+[place,time,light "
    "dir/temp]+2D storybook,clean line,cel shade' Neg:extra fingers,morph "
    "face,outfit/color swap,text,watermark,blur,dup.",
    "3 LOCK same seed/model;ref+prev frame(ref.75–.9,denoise.35–.55);"
    "LoRA/adapter pip_v1 w.7 if any;wardrobe/prop/bg;5–8s shots,cut on "
    "action,match eyeline/dir,end frame=next start.",
    "4 SOUND 1 cloned voice(pitch+2,145wpm),same preset;≤12 words/shot;"
    "TTS first,lip-sync wave A/E/I/O/M;voice−14LUFS,music−18,amb.−28,duck "
    "music8dB under voice,SFX=contact.",
    "5 QC reject mismatch;deflicker,inpaint hands/eyes,upscale2x,12→24fps,"
    "grain.03;export1080×1920 H.264 16Mbps AAC192k,captions.",
    "FIX drift→↑ref/LoRA,↓denoise;voice shift→reuse profile;flicker→lock "
    "seed+temp.denoise;lips off→retime phonemes,shorten.",
]
FORMULA = "\n".join(LINES)


def main() -> None:
    text = FORMULA.strip()
    if not 1 <= len(text) <= 1000:
        raise ValueError(f"entry length {len(text)} outside gate 1..1000")
    if not text.strip():
        raise ValueError("entry is only white space")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")
    print(f"wrote {len(text)} characters to {out_dir / 'entry.txt'}")


if __name__ == "__main__":
    main()
