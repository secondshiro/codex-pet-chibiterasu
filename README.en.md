# Chibiterasu · A little sun on your desktop

[简体中文](README.md) · English · [日本語](README.ja.md)

A cherry petal drifts past Chibi’s nose. Up comes a paw. By the time you get back to work, the little wolf has started digging a hole in the flowers.

![Chibiterasu reaching for a petal, running, watching Issun, digging and grinning](previews/poses.png)

**[Download the desktop pet](https://github.com/secondshiro/codex-pet-chibiterasu/releases/download/v1.0.0/chibiterasu-pet-v1.0.0.zip)** · [View the full sprite sheet](chibiterasu/spritesheet.png) · [Release notes](https://github.com/secondshiro/codex-pet-chibiterasu/releases)

This is an **unofficial, noncommercial fan work** inspired by Capcom’s *Ōkamiden*. It is not made or endorsed by Capcom or OpenAI.

In [the original game](https://news.capcomusa.com/lets/browse/ces-2011-okamiden), Chibiterasu is a young sun god who takes the form of a wolf pup. Together with [Kuni, Chibi’s first partner](https://news.capcomusa.com/lets/browse/okamiden-the-birth-and-production-of-kuni), and others, Chibi sets out to restore color to the world. Here that story shows up in little details: leaves spring up around Chibi’s paws and stay on the ground when the pup jumps.

### Installation

1. Unzip the download and copy just the `chibiterasu` folder. You do not need to run any scripts.
2. Place it in `~/.codex/pets/` on macOS or `%USERPROFILE%\.codex\pets\` on Windows. If you use a custom `CODEX_HOME`, put it in the `pets` subfolder there. Back up any existing folder with the same name elsewhere.
3. Check that `pet.json` and `spritesheet.png` are directly inside `pets/chibiterasu/`. In a compatible Codex desktop app, open **Settings → Pets**, refresh the list or restart the app, then select **Chibiterasu**.

### Watch the tip of Chibi’s nose

When Chibi looks down, Issun rests on the pup’s nose. At eye level or above, he springs up in a green spark with a warm yellow center. This little interaction was imagined for the desktop pet, not taken from a story scene.

There are **57 frames across nine animations**: catching petals, running right, running left, waving, jumping, slumping, sitting, digging and smiling. **16 separate gaze poses** follow, clockwise from the top in 22.5° steps. Each direction holds a single pose, so Issun does not keep bouncing while the gaze is still. The client determines which states and directions are shown.

For a client that accepts v2 PNGs, use the [original 1536 × 2288 sheet](chibiterasu/spritesheet.png?raw=1) with 192 × 208 cells. Do not resize the image for an older 1536 × 1872 importer.

### Credits

The artwork was made with AI assistance, then checked and assembled frame by frame. Issun’s glowing silhouette and the brushstrokes behind him were created separately for this release. See the [usage notes](LICENSE.md) and [Capcom’s fan content guidelines](https://www.capcom-games.com/ja-jp/fan-content-guidelines/).

Thanks to [AkaneTokui / codex-pet-amadeus](https://github.com/AkaneTokui/codex-pet-amadeus) for the packaging example. Our optional [atlas tool](tools/atlas.py) is adapted from [its source](https://github.com/AkaneTokui/codex-pet-amadeus/blob/main/tools/atlas.py) under the [MIT license](tools/LICENSE). That license does not cover the artwork, characters or previews.
