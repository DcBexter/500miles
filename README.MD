<h1 align="center"><img src="https://raw.githubusercontent.com/DcBexter/500miles/master/assets/logo.png" alt="500miles" width="800"></h1>

<p align="center">
<a href="../../releases/latest"><img src="https://img.shields.io/github/v/release/DcBexter/500miles?label=Version" alt="Version"></a>
<a href="../../actions/workflows/ci.yml"><img src="https://img.shields.io/github/actions/workflow/status/DcBexter/500miles/ci.yml?branch=master&amp;label=Build" alt="Build"></a>
<a href="../../actions/workflows/codeql.yml"><img src="https://img.shields.io/github/actions/workflow/status/DcBexter/500miles/codeql.yml?branch=master&amp;label=Security" alt="Security"></a>
<a href="../../releases"><img src="https://img.shields.io/github/downloads/DcBexter/500miles/total?label=Downloads" alt="Downloads"></a>
<a href="https://ko-fi.com/DcBexter"><img src="https://img.shields.io/badge/Ko--fi-support-FF5E5B?logo=kofi&amp;logoColor=white" alt="Ko-fi"></a>
</p>

<p align="center"><b>World of Warcraft addon that plays a random song while you auto-run</b></p>

Three songs are included. You can replace them with your own music.

## Install

1. Download the ZIP of the [latest release](https://github.com/DcBexter/500miles/releases/latest).
2. Extract it into the `Interface\AddOns` folder of your game, for example `World of Warcraft\_retail_\Interface\AddOns`. There should now be a folder named `500miles`.
3. Restart the game and start auto-running.

**Updates:** Add `https://github.com/DcBexter/500miles` to an addon manager that installs from GitHub, such as WowUp. Otherwise repeat the steps above.

## Use your own music

Put MP3 files into the `500miles` folder. Then open `500miles.lua` with a text editor and list them:

```lua
local musicList = {"myFavouriteSong1.mp3", "myCatSnoring.mp3"}
```

An update replaces this file, so keep a copy of your list.

Songs that fit well: *I'm Gonna Be* by The Proclaimers, *These Boots Are Made for Walkin'* by Nancy Sinatra, *Walking On Sunshine* by Katrina & The Waves, *Somewhere Over the Rainbow* by Israel Kamakawiwoʻole.

## Good to know

- **You hear nothing?** Turn up **Ambience** in the game's sound settings. The addon plays its music there.
- **Game versions:** Retail 12.1.7, Mists of Pandaria Classic 5.5.4, Classic Era, Hardcore and Season of Discovery 1.15.9, Burning Crusade Anniversary 2.5.6, Titan Reforged 3.80.2. It is checked automatically, but not in every game version itself. [Details](https://github.com/DcBexter/500miles/blob/master/COMPATIBILITY.md)
- **Game music:** The addon pauses it while a song plays and restores your setting afterwards.

---

Music: *Symphonie des Todes*, *Das Gelage* and *Die Letzten Heiden* by our band Widrir. © Widrir, all rights reserved.

[Report a problem](https://github.com/DcBexter/500miles/issues) · [For developers](https://github.com/DcBexter/500miles/blob/master/CONTRIBUTING.md) · [More software](https://dcbexter.github.io/en/)
