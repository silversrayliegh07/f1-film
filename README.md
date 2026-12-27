# f1-film

The code behind an 11 minute 3D cartoon about Formula 1: **What If Robert Pattinson Ran Ferrari?**

It is a fictional parody. An actor becomes Ferrari's boss, drives the car himself and wins the 2027 title. The 2027 season in it is made up. This project is not connected to Formula 1, the FIA, Ferrari, or any driver, actor, team or film studio.

There are no AI video clips and no race footage. The cars, people, tracks, signs and captions are drawn by the code in this repo.

## How the renderer works

It runs on the CPU. There is no game engine and no graphics card needed.

1. **C part (`eng/toon.c`)** draws the 3D. It takes triangles and fills the picture row by row, saving depth, direction and colour for each pixel. Then it adds shadows, flat cartoon shading, comic dots and black outlines.
2. **Python part (`eng/kit.py`)** builds the 3D shapes out of simple parts: the F1 car, toy people, trees, stands and tracks. It sends them to the C part through `ctypes`.
3. **2D part (`eng/gfx.py`)** draws text, speech bubbles, scoreboards and captions on top, using Skia.
4. **Film part (`eng/film.py`)** picks the right scene for each moment, adds the transitions and captions, and sends each frame to FFmpeg at 1920x1080, 30 frames a second.

The scenes are in `acts/`. There are 240 of them and 226 are used in the final film.

**Timing:** the film was first made for one voiceover and later moved to a new one. `timing/tmap.py` matches the words of both recordings and slides every scene to its new time.

**Points:** `scripts/make_season.py` makes up a full 24 race season where the points add up. `scripts/check_season.py` checks it against the story.

**Music:** `snd/score.py` writes the music as notes and plays them with FluidSynth. `snd/mix.py` makes some sound effects from maths and mixes everything under the voice.

## How to run it

You need Linux on an Intel or AMD processor with AVX2, Python 3, gcc, git and FFmpeg. I only tested it on Linux.

```bash
pip install -r requirements.txt
bash setup.sh                  # gets fonts and track maps, builds the C part
python3 scripts/preview.py 12 95.5 604   # draws 3 pictures to out/preview.jpg
```

To make the whole film (about 1 hour 15 minutes on 2 CPU cores):

```bash
python3 scripts/render.py 0 &
python3 scripts/render.py 1 &
wait
python3 scripts/join.py         # makes out/video.mp4
```

This gives you the film without sound. For the music on its own, install FluidSynth and the FluidR3 GM soundfont, then run `python3 snd/score.py`. The full mix also needs a voiceover saved as `vo.wav`.

## What is not in here

- the voiceover recording (only the words and their times, which the scenes need)
- the downloaded sound effects. `snd/mix.py` skips the ones it can't find
- the finished video and thumbnail
- the fonts and track maps. `setup.sh` downloads them from [Fontsource](https://fontsource.org) and [bacinger/f1-circuits](https://github.com/bacinger/f1-circuits) (MIT)

## What I did

I came up with the idea, made the voiceover with a text-to-speech tool, and directed the film. I chose what to keep and cut, and gave notes on each version until it was right.

I built it with **Claude Code**. Claude wrote the code in this repo from my direction. I did not write it by hand.
