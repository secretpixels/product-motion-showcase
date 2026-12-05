# Render pipeline

How the scenes of the catalog become one video in which every scene flows into the next. The reference scripts are in `scripts/` (`check_gaps.py`, `check_loop.py`) and `scripts/pipeline/` (`render_frames.py`, `measure.py`, `sfx.py`). They were written for one test project, so adapt the paths.

## Contents
- The idea
- The player and the planner
- The timing of one scene
- Measure first
- Draft, then final
- Gap check and loop check
- Exact length
- Sound events
- Traps

## The idea

The storyboard page (a tab in `assets/catalog.html`) can play the chosen scenes with `window.__real(spec)`. `spec` is a list of scene items: `{a, b, ids, off, rate, title}` taken from the storyboard cards (`data-rate` and `data-off` on a card set the hold speed and the start offset inside the scene).

The renderer asks the planner for a timeline in which the entry of scene B is the exit of scene A: they overlap in time. It then walks through the video frame by frame, sets the time and takes a screenshot (Playwright, headless Chrome). Everything on screen is a pure function of time, so any frame can be rendered on its own, in parallel.

## The player and the planner

- `window.__rpplan(W, cfg, dlast)`: builds the timeline. `W` is the list of overlap windows (seconds), `cfg` one entry per scene, `dlast` the length of the last scene (a delivered logo animation, for example).
- `window.__rpdet(t)`: set the whole video to time `t` (call it before every screenshot).
- `window.__rpscene(i, s)`: show scene `i` alone at its own time `s`. Used to measure.
- `window.__rpfit()`: re-measure the text after the fonts have loaded.
- `window.__rpT` is the total length. `window.__rpA` is the start time of every scene.

Per scene, `cfg` can hold:

| Key | Meaning |
| --- | --- |
| `e: [e0, e1]` | The native entry window: the part of the scene that is the entry. It is stretched over the overlap window `W`. |
| `x: [x0, x1]` | The native exit window: when the scene leaves. It plays during the overlap with the next scene. |
| `only: n` | For a text scene with several phrases: show only phrase `n`. |
| `dl` | Entry delay inside `W`. Until it has passed the scene is invisible, so its first word does not hang in view while the scene before is still leaving. |
| `push: true` | The scene is wrapped as one block, enters from below with an ease-out and leaves upward. |

Start times follow from the windows: scene `i+1` starts at `A_i + W_i + (x0_i - e1_i) / rate_i`.

## The timing of one scene

- Entry: `s = e0 + (u - dl) / (W - dl) * (e1 - e0)` while `u < W`. The native entry is stretched or squeezed to fit the overlap.
- Hold: `s = e1 + (u - W) * rate`. The rate speeds the still part up or slows it down. This is where you win or lose seconds.
- Exit: `s = x0 + (t - A_next) / W_next * (x1 - x0)`.

## Measure first

Do not guess `e` and `x`. Native exits of the catalog scenes are short (0.1 to 0.3 s) and followed by a long still hold. Run `scripts/pipeline/measure.py`: it shows each scene alone on a magenta backdrop and writes how much of the frame is covered at each native time. Pick `e1` where the entry is done, and `x0`/`x1` around the real exit. Then build the overlap on those numbers.

## Draft, then final

1. Draft: 960x540, JPEG, four parallel chunks. Check with the gap check and a contact sheet.
2. After the user's yes: final at 1920x1080, JPEG quality 95. Layout in pixels (anything you place by hand, such as a URL under the logo) must be doubled, and checked again.
3. Mux with ffmpeg: `-framerate 25 -i f%04d.jpg -i sfx.wav -af apad -t 30 -c:v libx264 -preset slow -crf 16 -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart`.

Regenerate the storyboard page after every change to the catalog, the cards or the brand file (build, theme, inject the cards). An old page gives old behaviour and errors such as `__rpplan is not a function`.

## Gap check and loop check

- `scripts/check_gaps.py frames_dir [bg_hex] [fps]`: finds runs of two or more frames that only show the background. Any run is a hole between two scenes. Fix it with a shorter `dl`, a later `x0` or a longer `W`. A run of one frame is fine.
- `scripts/check_loop.py first.jpg last.jpg`: the last frame must equal frame 0. If it does not, something exists in one and not in the other (a URL, a caption), or sits one pixel apart at one resolution.

## Exact length

30 seconds at 25 fps is 750 frames. Tune the rates of the longest holds until the planner's total (`__rpT`) is just under the target, then render exactly that many frames. The last frames are the still end card, so a few hundredths of a second over is harmless. Pad the audio with `apad` and cut at the target (`-t 30`), so picture and sound are both exactly that long.

## Sound events

Every sound has a cause on screen. Whoosh at the start of every scene (a little before it), a swish for a card or a word, a click for a press, a deeper whoosh for the big move. Place each event from the scene's own timeline through the same mapping the planner uses: `real_time = A_i + W + (native - e1) / rate`. Change the planner or the rates, and the events move with them: recompute them every time.

## Traps

- A scene with an opaque `.screen` background covers the scene before it, so an overlap turns into a hard cut. Make the scene background transparent and put one static backdrop behind everything.
- A child with `visibility: visible` shows through a hidden parent. Hide inactive scenes with `opacity: 0` as well.
- A scene that is wrapped for the overlap must not be unwrapped by its own `reg()` call, or it enters instantly. Give it its own wrapper.
- A text that has not started yet must be invisible (use `dl`), not frozen in its first state.
- Words that look glued together ("readytocopy") in one frame are the animation in flight, not a bug. Check the next frames before you fix anything.
- When you patch the player with a string replace, read the real text first, or the replace silently does nothing.
- The soft logo: a delivered animation at a low resolution (for example 540x540) is soft at 1080p. Ask for a bigger file or a vector.
