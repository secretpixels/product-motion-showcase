# Brand video

## Contents
- Formats
- Length and loop
- Story pattern
- Rhythm
- Small touches
- Music
- Studying earlier work

## Formats

| Ratio | Use | Size |
| --- | --- | --- |
| 16:9 | YouTube, site, presentations | 1920x1080 |
| 9:16 | Reels, Stories, TikTok | 1080x1920 |
| 1:1 | Square feed video | 1080x1080 |
| 4:5 | Feed video, portrait | 1080x1350 |
| 4:3 | My portfolio frame | 1600x1200 |

25 or 30 fps. When the user already has a frame or template, take the format from that. The catalog shows every scene as a 16:9 composition in each ratio. At build time the layout is adapted to the chosen ratio.

## Length and loop

Default: about 30 seconds, built on whole bars when there is music, ending on a seamless loop. A story that needs more room can run longer. Say so and keep each scene as short as it can be. Examples of whole-bar lengths: 120 BPM x 15 bars = 30 seconds, 132 BPM x 44 bars = 80 seconds.

## Story pattern

The user picks scenes from the catalog (`catalog.md`). Put them in an order that tells a story. A pattern that works:

1. **A statement**, typed or revealed word by word (group 2).
2. **The brand or product reveal**, with its logo animation (9.1) or an opening (group 1).
3. **The explanation in parts**, one part per scene: voice, type, colour, motion, how it works. Use the mosaic (group 5), the ring (group 3) or a process (9.2).
4. **The brand applied**: a device (group 7), UI in motion (group 4), a gallery or a card wall (6.2, 6.3), numbers (group 8).
5. **A finale**: the logo animates or morphs, then an end card, and the end joins the start.

Four to eight scenes fit a video of 30 seconds. More scenes means shorter scenes, not a longer video.

When the user supplies assets (pieces of a UI, images, icons), present them as a component grid, a gallery, a device with a grid around it, or, when both layouts exist, a web page that morphs into its mobile layout. See `presentation-scenes.md`.

## Rhythm

Calm scenes with long holds first, then cuts that accelerate towards a climax (in one of my videos the gap between cuts shrinks from about 0.9 seconds to 0.1 seconds). Or no hard cuts at all: one stream of morphs where each element turns into the next. Scenes overlap, so the next one starts while the last one is still leaving. For an energetic video (kinetic text, short scenes, cuts on the beat) use the fast style in `fast-style.md`.

## Small touches

A button that morphs into a smiley and then into the logo. Statements that are typed out. A switch from a dark scene to a full-bleed brand colour marks a new part of the story.

## Music

If there is music, it starts with a hook and ends for real, with a stinger (a bass hit or a whoosh) as the final logo animates. See `sound-and-music.md`.

## Studying earlier work

Ask the user whether they have earlier videos or motion pieces to share. Study them before designing: look at the cut rhythm, how type and images move, and how the story is paced. This needs a file the assistant can open and frames it can extract (for example with ffmpeg). A link to a streaming page is not enough: ask for the file.
