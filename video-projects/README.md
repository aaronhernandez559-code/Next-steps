# John Wick recap videos (HyperFrames)

Short narrated recap videos of the first John Wick film, built with [HyperFrames](https://hyperframes.heygen.com)
(HTML + GSAP, rendered to MP4). Everything is original: motion graphics, a synthesized score and a text-to-speech
voice (Kokoro-82M). There is no footage or artwork from the film.

Each folder is a standalone HyperFrames project (`npm run dev` to preview, `npm run render` to render).

| Folder | What it is |
| --- | --- |
| `my-video/` | First experiment: a 15-second "Hello" intro, with and without a voiceover. |
| `wick-recap/` | 56-second recap as noir title cards with narration and music. |
| `wick-sincity/` | The same recap restyled black/white with spot-color red, rain, a skyline and animated stick figures. |
| `wick-lowpoly/` | The recap with faceted low-poly figures, red rim light, floating shards and dust. |
| `wick-motiontest/` | A 10-second test clip of the new body motion (walk bob and hip sway, lunge, recoil, hop-turn, hero pose). |

Rendered videos are in each project's `renders/` folder.

## tools/

`tools/gen_*.py` generate the `index.html` of the later projects (`gen_sin2.py` -> `wick-sincity`, `gen_low.py` ->
`wick-lowpoly`, `gen_motion.py` -> `wick-motiontest`), and `scenes.json` holds the narration lines and clip durations.
They were written to run in a scratch folder: they hard-code a `SP` path near the top, so change it to this folder
before running. Voice clips were made with `hyperframes tts` and the music and sound effects were synthesized with numpy.

## Status

Work in progress: the body-motion changes (rounded torso, feet at the ankles, recoil, bob) are in `wick-motiontest`
and the `gen_low.py` generator, but the full `wick-lowpoly` video has not been re-rendered with them yet.
