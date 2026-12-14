# Lock the Character, Lock the Look

[![make.fun](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-lock-the-character-lock-the-look-5384e976)
[![rank](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/lebahclipper/lock-the-character-lock-the-look/rank.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-lock-the-character-lock-the-look-5384e976)
[![reward](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/lebahclipper/lock-the-character-lock-the-look/reward.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-lock-the-character-lock-the-look-5384e976)

Entry for the make.fun bounty "Lock the Character, Lock the Look": one
reusable AI video formula that keeps an animated character recognizable in
every shot, with a steady voice, clean sound and a polished finish. The
program writes the formula (986 characters, gate limit 1,000) to
`entry.txt` in the output directory.

## The formula

> CHARACTER-LOCK (Pip,8yo fox courier)
> 1 REF front/¾/side/back,neutral+6 expr,3 poses;anchors verbatim:round amber eyes,L-cheek star freckle,teal bob,orange scarf,cream tunic,satchel,3-head;#0E7C86/#F28C28/#FFF3D6.
> 2 SHOT '[anchors]+[1 verb]+[CU/MS/WS,lens,move]+[place,time,light dir/temp]+2D storybook,clean line,cel shade' Neg:extra fingers,morph face,outfit/color swap,text,watermark,blur,dup.
> 3 LOCK same seed/model;ref+prev frame(ref.75–.9,denoise.35–.55);LoRA/adapter pip_v1 w.7 if any;wardrobe/prop/bg;5–8s shots,cut on action,match eyeline/dir,end frame=next start.
> 4 SOUND 1 cloned voice(pitch+2,145wpm),same preset;≤12 words/shot;TTS first,lip-sync wave A/E/I/O/M;voice−14LUFS,music−18,amb.−28,duck music8dB under voice,SFX=contact.
> 5 QC reject mismatch;deflicker,inpaint hands/eyes,upscale2x,12→24fps,grain.03;export1080×1920 H.264 16Mbps AAC192k,captions.
> FIX drift→↑ref/LoRA,↓denoise;voice shift→reuse profile;flicker→lock seed+temp.denoise;lips off→retime phonemes,shorten.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 -P -s main.py
cat /tmp/out/entry.txt
```

Standard library only, deterministic, no network.
