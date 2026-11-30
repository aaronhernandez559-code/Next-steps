# DORIAN: gothic-luxe trailer (work in progress)

A vertical (1080x1920, YouTube Shorts) trailer for a modern retelling of Oscar Wilde's
*The Picture of Dorian Gray* (1890, public domain), built with [HyperFrames](https://hyperframes.heygen.com).

This is the **second visual approach**. The first (faceted low-poly figures, landscape) was too cold for a story about
beauty, so this one aims for a warm, cinematic Victorian-gothic look instead: gilded frames, candlelight, a crystal
chandelier, a painted portrait that decays, formal-wear silhouettes, and big bold captions with the spoken word
highlighted in yellow. Everything is original vector art (SVG) animated with GSAP: no photos and no film footage.

- `assets/` narration clips (`vo-XX.wav`, Kokoro-82M text-to-speech) and the synthesized score.
- `tools/script.json` narration lines and measured clip durations; `tools/timeline.json` scene timings and sound-effect marks.
- `tools/lux.py` the vector art kit (frames, profile portraits, candles, chandelier, bokeh, silhouettes).
- `index.html` is generated from the tools; right now it is the component test sheet.

## Status

Built: all 14 scenes, word-by-word captions (spoken word in yellow), cross-dissolves, narration and score.
Rebuild with `python3 tools/gen_gothic.py` (writes `index.html`), then `npm run check` and `npm run render`.
The rendered video is `renders/dorian-gothic.mp4`.

Notes: the art is flat vector, so faces are painted profiles and the people are silhouettes; it will not look as
photographic as AI-generated stills. To go further, drop generated images into `assets/` and animate them with
slow pushes, parallax and the same captions.
