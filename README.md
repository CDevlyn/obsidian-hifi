# HiFi

A light and dark theme for [Obsidian](https://obsidian.md), inspired by a 1971 stereo tuner, the Sony ST-80F, and a little by the TA-88 amplifier made to stand beside it.

![HiFi in dark mode: tabs as a tuning scale behind black glass, a brushed metal front and walnut sides](pictures/dark.png)

Your tabs are stations on a tuning scale, with a white pointer at the open one. Around them are brushed metal, black glass and wood. Light mode is the tuner by day and dark mode is the same set at night.

![HiFi in light mode](pictures/light.png)

## Install

You need Obsidian 1.16 or later.

1. In Obsidian, open **Settings > Appearance** and press **Manage** beside **Themes**.
2. Search for **HiFi**, open it, and press **Install and use**.

HiFi is also [listed in Obsidian's directory](https://community.obsidian.md/themes/hifi), with a button that opens it in the app.

For the options below, also install the [Style Settings](https://github.com/community-archive/obsidian-style-settings) plugin.

### Install by hand

1. Press the folder button beside **Themes** in **Settings > Appearance**. Your vault's themes folder opens.
2. Make a folder named `HiFi` in it.
3. Download `theme.css` and `manifest.json` from the [latest release](https://github.com/CDevlyn/obsidian-hifi/releases/latest) and put both in that folder.
4. Press the reload button beside the folder button, then pick **HiFi** from the list.

## Options

- **Dial lamp:** always on, always off, or following your computer's clock. Following the clock needs the [HiFi Companion](https://community.obsidian.md/plugins/hifi-companion) plugin.
- **Dial lamp color:** warm, green, white or your own. It is also the accent color. HiFi doesn't use the accent color from Obsidian's Appearance settings.
- **Finish:** what the two sides are made of. There are eight woods, three paints, aluminum, Bakelite, ivory plastic, smoked glass, and a color of your own.
- **Sides:** slim, wide or none.
- **Metal tone:** bright, champagne, silver, steel, gunmetal or black.
- **Small things:** plain metal, no scale marks, one color for all tabs, heading lettering, your own capitals, and light code blocks in light mode.
- **Plugins:** Notebook Navigator, File Tree Alternative, Floating TOC, Omnisearch and Pretty Properties can each have their own look back.

![All sixteen finishes, each half in light mode and half in dark mode](pictures/finishes.jpg)

![The six metal tones, each half in light mode and half in dark mode](pictures/metal-tones.jpg)

## A new tab page to match

[HiFi Companion](https://github.com/CDevlyn/obsidian-hifi-companion) is a separate plugin, also in Obsidian's directory. It fills the new tab page with a large tuning dial, small dials, a meter, faders, lamps and switches. HiFi works without it.

## Good to know

- Obsidian opens Settings in a window of its own, and a theme can't draw a shadow outside a window. HiFi gives that window a black title bar and your finish on both sides. For a real shadow, turn off **Open settings in new window** in Obsidian's interface settings.
- HiFi has been used on the desktop. It hasn't been tested on phones and tablets.
- The theme loads nothing from the internet.

## Build

`source/css` holds the theme in numbered parts, and `10-tokens.css` has all the colors. `python3 source/build.py .` writes `theme.css`.

The metal and the woods are drawn by `source/make_assets.py` and `source/make_woods.py`, not taken from photos. See each file for what it needs.

## License

Copyright (C) 2026 CDevlyn

HiFi is free software under the [GNU General Public License](LICENSE), version 3 or, at your option, any later version. It comes with no warranty.

The two fonts inside the theme are cut-down, renamed copies of [Mona Sans](https://github.com/github/mona-sans) and [Sofia Sans Extra Condensed](https://github.com/lettersoup/Sofia-Sans). They stay under the SIL Open Font License 1.1, with the texts in [licenses](licenses).

HiFi is an independent project. It isn't made, sponsored or endorsed by Sony or Obsidian. The pictures show made-up notes.
