# Device scenes

Scenes 7.1 to 7.5 in the catalog, and any scene that shows a real app or website in motion. The product is on screen inside a device, and the motion happens inside the screen.

## Contents
- Variants
- Material
- How a device scene runs
- Tap indicator
- Timing
- Details I like
- Text
- Unisex
- Background

## Variants

- **7.1 Phone slide.** A phone slides in, shows its screen and slides out.
- **7.2 Phone centred.** One phone, centred, with the screen content moving inside it.
- **7.3 Phone + text.** The same phone on the right, a short text on the left.
- **7.4 Desktop centred.** A plain window with no browser around it, centred, with the page moving inside it.
- **7.5 Desktop + text.** The same window on the right, a short text on the left.

7.3 and 7.5 are the only scenes where text sits next to a device. All other text gets its own scene.

For a longer, flow-style device scene, use one of my frames (`frames.md`). The device and the background stay still, and all motion happens inside the screen. A second device can come in when it makes something clearer.

## Material

Static screens are best: I animate them myself (`ui-motion.md`). If the user cannot supply them, a screen recording works.

## How a device scene runs

1. The device arrives, or is already centred.
2. One realistic flow of three to six screens, used the way a real person would use them. Show every tap with a tap indicator.
3. The device leaves, or turns into the next shot (rule 3 in `SKILL.md`).

## Tap indicator

A white circle with a soft shadow where the finger lands. On a website I have used a ring in the accent colour.

## Timing

- A page slide between steps: about 0.65 seconds (20 frames at 30 fps). The same kind of step gets the same duration over the same distance.
- A long scroll: 1.0 to 1.3 seconds.
- A small shift: 0.3 to 0.4 seconds.
- Ease: my 80/80 (`timing-and-easing.md`). Motion blur on everything that moves.

## Details I like

- Text that is typed live: amounts and words appear as they are typed.
- Text that is revealed line by line with a mask.
- Blur when items swap, for example in a carousel.
- A little blur on spinning 3D objects, on top of the motion blur.
- Static screens get subtle UI motion (`ui-motion.md`). Recordings stay as they are.

## Text

Apart from 7.3 and 7.5, text never sits next to, above or below a device. It gets its own scene between the screens. See `text-animation.md`.

## Unisex

Apps are unisex: no status bar, notch, Dynamic Island, home indicator or navigation bar. Websites have no browser around them: no tabs, address bar, toolbars or scrollbars. See `frames.md`.

## Background

See `frames.md`.
