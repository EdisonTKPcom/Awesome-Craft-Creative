<div align="center">

# Awesome Craft Creative [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

> A curated list of open-source creative apps, including the storytold Craft App Suite and tools for photo, video, animation, 3D, audio and design.

<img src="assets/craft-creative.svg" alt="Pixel-art studio with a window, an easel, a colour palette, a vector path, a waveform and a film strip, labelled CRAFT CREATIVE" width="100%">

![Tools](https://img.shields.io/badge/tools-63-6366f1?style=for-the-badge)
[![Categories](https://img.shields.io/badge/categories-11-0ea5e9?style=for-the-badge)](#contents)
[![Combined stars](https://img.shields.io/badge/combined_stars-879.7k-f59e0b?style=for-the-badge&logo=github)](#-leaderboard)
[![Stars](https://img.shields.io/github/stars/EdisonTKPcom/Awesome-Craft-Creative?style=for-the-badge&color=22c55e)](https://github.com/EdisonTKPcom/Awesome-Craft-Creative/stargazers)
[![Last commit](https://img.shields.io/github/last-commit/EdisonTKPcom/Awesome-Craft-Creative?style=for-the-badge&color=ec4899)](https://github.com/EdisonTKPcom/Awesome-Craft-Creative/commits/main)

</div>

Open-source tools now cover a large part of a creative studio: photo and raster editors, vector and layout apps, video editors, animation and compositing, 3D and CAD, audio workstations, and PDF tools, plus a new Rust suite from storytold. Every GitHub entry below was checked on 2026-11-15. Check each project's licence before you ship or sell work made with it.

The featured Craft App Suite is young, and many of its apps describe themselves as clean-room reimplementations. Check maturity before production use.

## Contents

- [Dashboard](#dashboard)
- [Craft App Suite](#craft-app-suite)
- [Photo and raster](#photo-and-raster)
- [Vector](#vector)
- [Video](#video)
- [Motion and compositing](#motion-and-compositing)
- [Animation](#animation)
- [3D and CAD](#3d-and-cad)
- [Audio](#audio)
- [Layout and documents](#layout-and-documents)
- [Interface design](#interface-design)
- [PDF](#pdf)
- [Related lists](#related-lists)
- [Star history](#star-history)

## Dashboard

<style>
.ev-fact{border-bottom:3px solid #0f172a;padding-bottom:1px}
.ev-goal{border-bottom:3px dashed #0f172a;padding-bottom:1px}
.ev-est{border-bottom:3px dotted #0f172a;padding-bottom:1px}
</style>

<table>
<tr>
<td align="center"><h2><span class="ev-fact">63</span></h2>listed projects</td>
<td align="center"><h2><span class="ev-fact">11</span></h2>categories</td>
<td align="center"><h2><span class="ev-est">879.7k</span></h2>combined GitHub stars</td>
<td align="center"><h2><span class="ev-est">146.0k</span></h2>combined forks</td>
<td align="center"><h2><span class="ev-est">58/63</span></h2>pushed in the last 30 days</td>
<td align="center"><h2><span class="ev-fact">10</span></h2>languages</td>
</tr>
</table>

**Evidence tags**

<table>
<tr><th>Tag</th><th>Style</th><th>Meaning</th></tr>
<tr><td><span class="ev-fact">FACT</span></td><td>solid underline</td><td>A measured figure, with the source named.</td></tr>
<tr><td><span class="ev-goal">GOAL</span></td><td>dashed underline</td><td>A stated roadmap, price, ship date or plan, not a result.</td></tr>
<tr><td><span class="ev-est">ESTIMATE</span></td><td>dotted underline</td><td>A sum or count we computed from the facts.</td></tr>
</table>

This snapshot's dashboard has no GOAL figures. None of the dashboard numbers come from project roadmaps.

**Sources and method**

- Star counts for the storytold Craft App Suite repositories are <span class="ev-fact">FACT</span> values from the GitHub REST API (`GET /repos/{owner}/{repo}`) on 2026-11-15.
- Star counts, fork counts, licences and archived flags for the other repositories are <span class="ev-fact">FACT</span> values from each project's public GitHub repository page on 2026-11-15. The unauthenticated GitHub REST API was rate-limited on the machine that built this snapshot, so those pages were used instead of `GET /repos`.
- Last-push dates are <span class="ev-fact">FACT</span> values from each repository's commits Atom feed on 2026-11-15. Existence of every GitHub URL was checked with `git ls-remote`.
- Primary languages are <span class="ev-fact">FACT</span> values from the shields.io GitHub linguist language badge on 2026-11-15. Repositories with no detectable language are omitted from the language count.
- Combined stars (<span class="ev-est">879.7k</span>) and combined forks (<span class="ev-est">146.0k</span>) are <span class="ev-est">ESTIMATE</span>s: the arithmetic sum of those per-repository FACT counts, with no weighting and no unique-user deduplication. A person who stars two projects is counted twice. The totals cover only repositories for which that field was counted.
- Pushed in the last 30 days (<span class="ev-est">58/63</span>) is an <span class="ev-est">ESTIMATE</span>: the number of listed repositories whose FACT last-push date is on or after 2026-10-16.
- Language and category counts, and the licence badges, are <span class="ev-est">ESTIMATE</span>s of FACT fields. Star badges next to each entry update live and may differ from this snapshot.

### 🏆 Leaderboard

Star counts in this table are FACT values from the snapshot. The bars are only a visual scale.

<table>
<tr><th>Rank</th><th>Project</th><th>Kind</th><th align="right">Stars</th><th></th></tr>
<tr><td align="center">🥇</td><td><b>OpenDesign</b></td><td>Interface design</td><td align="right"><span class="ev-fact">107.9k</span></td><td><code>████████████████████</code></td></tr>
<tr><td align="center">🥈</td><td><b>Stirling PDF</b></td><td>PDF</td><td align="right"><span class="ev-fact">96.6k</span></td><td><code>██████████████████</code></td></tr>
<tr><td align="center">🥉</td><td><b>PhotoCraft</b></td><td>Craft App Suite</td><td align="right"><span class="ev-fact">79.5k</span></td><td><code>███████████████</code></td></tr>
<tr><td align="center">4</td><td><b>Penpot</b></td><td>Interface design</td><td align="right"><span class="ev-fact">62.4k</span></td><td><code>████████████</code></td></tr>
<tr><td align="center">5</td><td><b>Typst</b></td><td>Layout and documents</td><td align="right"><span class="ev-fact">57.2k</span></td><td><code>███████████</code></td></tr>
<tr><td align="center">6</td><td><b>ArtCraft</b></td><td>Craft App Suite</td><td align="right"><span class="ev-fact">41.1k</span></td><td><code>████████</code></td></tr>
<tr><td align="center">7</td><td><b>FreeCAD</b></td><td>3D and CAD</td><td align="right"><span class="ev-fact">35.5k</span></td><td><code>███████</code></td></tr>
<tr><td align="center">8</td><td><b>Craft Anything</b></td><td>Craft App Suite</td><td align="right"><span class="ev-fact">33.4k</span></td><td><code>██████</code></td></tr>
<tr><td align="center">9</td><td><b>Graphite</b></td><td>Vector</td><td align="right"><span class="ev-fact">27.9k</span></td><td><code>█████</code></td></tr>
<tr><td align="center">10</td><td><b>Blender</b></td><td>3D and CAD</td><td align="right"><span class="ev-fact">22.0k</span></td><td><code>████</code></td></tr>
</table>


### Stars by category

These category totals are ESTIMATE sums of the per-repository FACT star counts.

```mermaid
pie showData
    title Combined GitHub stars by category
    "Craft App Suite" : 290861
    "Photo and raster" : 42223
    "Vector" : 32074
    "Video" : 40861
    "Motion and compositing" : 7768
    "Animation" : 13262
    "3D and CAD" : 81991
    "Audio" : 35169
    "Layout and documents" : 62504
    "Interface design" : 170312
    "PDF" : 102699
```

### Licences

![Apache-2.0](https://img.shields.io/badge/Apache--2.0-27-64748b?style=flat-square) ![GPL-3.0](https://img.shields.io/badge/GPL--3.0-14-64748b?style=flat-square) ![Custom](https://img.shields.io/badge/Custom-11-64748b?style=flat-square) ![GPL-2.0](https://img.shields.io/badge/GPL--2.0-4-64748b?style=flat-square) ![None](https://img.shields.io/badge/None-3-64748b?style=flat-square) ![MIT](https://img.shields.io/badge/MIT-2-64748b?style=flat-square) ![LGPL-2.1](https://img.shields.io/badge/LGPL--2.1-1-64748b?style=flat-square) ![MPL-2.0](https://img.shields.io/badge/MPL--2.0-1-64748b?style=flat-square)

These badge counts are ESTIMATE tallies of the SPDX identifier GitHub returned for each repository. "Custom" or "None" means GitHub could not match a standard SPDX licence. Read each project licence before you use it commercially.

## Craft App Suite

The [Craft App Suite](https://github.com/storytold) is a family of open-source creative apps from storytold, the team behind ArtCraft. The apps are written from scratch in Rust and, except where noted, use the Apache-2.0 licence. Shared libraries, the launcher, translations, plug-ins, agent skills and docs live in the same organisation.

The suite is young: most of these repositories were first pushed this week. Many of the apps describe themselves as clean-room reimplementations. Check the project's maturity, tests and licence before you use one in production.

**Start here for video:** FilmCraft and EffectCraft, listed below, are the two to try first if you make video. That is a pointer to where to look in a young suite, not an endorsement of quality or a claim that they are production-ready.


### Apps

- [AniCraft](https://github.com/storytold/anicraft) - 2D animation editor in the Craft App Suite, written from scratch in Rust. ![Stars](https://img.shields.io/github/stars/storytold/anicraft?style=flat-square&label=%E2%AD%90)
- [ArtCraft](https://github.com/storytold/artcraft) - Crafting engine for artists, designers and filmmakers, and the namesake of the suite. ![Stars](https://img.shields.io/github/stars/storytold/artcraft?style=flat-square&label=%E2%AD%90)
- [CADCraft](https://github.com/storytold/cadcraft) - CAD design and drafting app. The repository describes itself as a clean-room application in Rust. ![Stars](https://img.shields.io/github/stars/storytold/cadcraft?style=flat-square&label=%E2%AD%90)
- [DeckCraft](https://github.com/storytold/deckcraft) - Presentation and slide app. The repository describes itself as a clean-room reimplementation in Rust. ![Stars](https://img.shields.io/github/stars/storytold/deckcraft?style=flat-square&label=%E2%AD%90)
- [DesignCraft](https://github.com/storytold/designcraft) - Page and layout design editor, written from scratch in Rust. ![Stars](https://img.shields.io/github/stars/storytold/designcraft?style=flat-square&label=%E2%AD%90)
- [EffectCraft](https://github.com/storytold/effectcraft) - Motion graphics and compositing tool, written from scratch in Rust. See the Start here for video note above. ![Stars](https://img.shields.io/github/stars/storytold/effectcraft?style=flat-square&label=%E2%AD%90)
- [FigCraft](https://github.com/storytold/figcraft) - Interface design and prototyping app. The repository describes itself as a clean-room reimplementation of collaborative design workflows. ![Stars](https://img.shields.io/github/stars/storytold/figcraft?style=flat-square&label=%E2%AD%90)
- [FilmCraft](https://github.com/storytold/filmcraft) - Nonlinear video editor, written from scratch in Rust. See the Start here for video note above. ![Stars](https://img.shields.io/github/stars/storytold/filmcraft?style=flat-square&label=%E2%AD%90)
- [GridCraft](https://github.com/storytold/gridcraft) - Spreadsheet app. The repository describes itself as a clean-room spreadsheet in Rust. ![Stars](https://img.shields.io/github/stars/storytold/gridcraft?style=flat-square&label=%E2%AD%90)
- [LightCraft](https://github.com/storytold/lightcraft) - Non-destructive photo editor, written from scratch in Rust. ![Stars](https://img.shields.io/github/stars/storytold/lightcraft?style=flat-square&label=%E2%AD%90)
- [MaterialCraft](https://github.com/storytold/materialcraft) - Node-based material designer, written from scratch in Rust. ![Stars](https://img.shields.io/github/stars/storytold/materialcraft?style=flat-square&label=%E2%AD%90)
- [PdfCraft](https://github.com/storytold/pdfcraft) - PDF reader and editor, written from scratch in Rust. ![Stars](https://img.shields.io/github/stars/storytold/pdfcraft?style=flat-square&label=%E2%AD%90)
- [PhotoCraft](https://github.com/storytold/photocraft) - Photo editor, written from scratch in Rust. ![Stars](https://img.shields.io/github/stars/storytold/photocraft?style=flat-square&label=%E2%AD%90)
- [SoundCraft](https://github.com/storytold/soundcraft) - Digital audio workstation. The repository describes itself as a clean-room DAW in Rust. ![Stars](https://img.shields.io/github/stars/storytold/soundcraft?style=flat-square&label=%E2%AD%90)
- [TextureCraft](https://github.com/storytold/texturecraft) - 3D texture painting tool, written from scratch in Rust. ![Stars](https://img.shields.io/github/stars/storytold/texturecraft?style=flat-square&label=%E2%AD%90)
- [VectorCraft](https://github.com/storytold/vectorcraft) - Vector art tool, written from scratch in Rust. ![Stars](https://img.shields.io/github/stars/storytold/vectorcraft?style=flat-square&label=%E2%AD%90)
- [WordCraft](https://github.com/storytold/wordcraft) - Word processor. The repository describes itself as a clean-room word processor in Rust. ![Stars](https://img.shields.io/github/stars/storytold/wordcraft?style=flat-square&label=%E2%AD%90)

### Shared libraries and docs

- [Craft AI Integrations](https://github.com/storytold/craft-ai-integrations) - AI layer for the Craft apps, covering providers, API keys and client widgets. The repository describes itself as a first draft. ![Stars](https://img.shields.io/github/stars/storytold/craft-ai-integrations?style=flat-square&label=%E2%AD%90)
- [Craft Anything](https://github.com/storytold/craft-anything) - Guide and tooling for understanding how existing software works and crafting your own. ![Stars](https://img.shields.io/github/stars/storytold/craft-anything?style=flat-square&label=%E2%AD%90)
- [Craft Extensions](https://github.com/storytold/craft-extensions) - Shared themes, plug-ins and an on-disk store for the suite. The repository describes the contract as provisional. ![Stars](https://img.shields.io/github/stars/storytold/craft-extensions?style=flat-square&label=%E2%AD%90)
- [Craft Fonts](https://github.com/storytold/craft-fonts) - Shared fonts for the Craft apps. ![Stars](https://img.shields.io/github/stars/storytold/craft-fonts?style=flat-square&label=%E2%AD%90)
- [Craft i18n](https://github.com/storytold/craft-i18n) - Shared translation catalogues and checks for the Craft apps. ![Stars](https://img.shields.io/github/stars/storytold/craft-i18n?style=flat-square&label=%E2%AD%90)
- [Craft Launcher](https://github.com/storytold/craft-launcher) - App launcher for the Craft App Suite. ![Stars](https://img.shields.io/github/stars/storytold/craft-launcher?style=flat-square&label=%E2%AD%90)
- [Craft Libs](https://github.com/storytold/craft-libs) - Shared Rust libraries used by the Craft apps. ![Stars](https://img.shields.io/github/stars/storytold/craft-libs?style=flat-square&label=%E2%AD%90)
- [Craft Skills](https://github.com/storytold/craft-skills) - Corpus of agent skills for developing and using the Craft apps. GitHub reports no licence file, so read the repository before you use it. ![Stars](https://img.shields.io/github/stars/storytold/craft-skills?style=flat-square&label=%E2%AD%90)
- [Craft Wiki](https://github.com/storytold/craft-wiki) - Documentation wiki for ArtCraft and the Craft apps. GitHub reports no licence file, so read the repository before you use it. ![Stars](https://img.shields.io/github/stars/storytold/craft-wiki?style=flat-square&label=%E2%AD%90)

## Photo and raster

Open-source photo editors, raw developers and painting apps. GIMP's GitHub tree is a read-only mirror of the official GNOME GitLab repository.

- [darktable](https://github.com/darktable-org/darktable) - Photography workflow app and raw developer. ![Stars](https://img.shields.io/github/stars/darktable-org/darktable?style=flat-square&label=%E2%AD%90)
- [GIMP](https://github.com/GNOME/gimp) - Raster image editor. This GitHub repository is a read-only mirror of the official GNOME GitLab tree. GitHub reports no standard SPDX licence, so read the repository, including any licence files in the tree, before you use it. ![Stars](https://img.shields.io/github/stars/GNOME/gimp?style=flat-square&label=%E2%AD%90)
- [Krita](https://github.com/KDE/krita) - Digital painting and illustration app, built on KDE and Qt. ![Stars](https://img.shields.io/github/stars/KDE/krita?style=flat-square&label=%E2%AD%90)
- [MyPaint](https://github.com/mypaint/mypaint) - Painting app designed for graphics tablets, with a simple interface and a focus on brushes. ![Stars](https://img.shields.io/github/stars/mypaint/mypaint?style=flat-square&label=%E2%AD%90)
- [Pinta](https://github.com/PintaProject/Pinta) - Simple GTK painting and image-editing program. ![Stars](https://img.shields.io/github/stars/PintaProject/Pinta?style=flat-square&label=%E2%AD%90)
- [RawTherapee](https://github.com/RawTherapee/RawTherapee) - Cross-platform raw photo processing program. ![Stars](https://img.shields.io/github/stars/RawTherapee/RawTherapee?style=flat-square&label=%E2%AD%90)

## Vector

Vector drawing tools, including Inkscape's official GitLab project (linked from its GitHub presence) and Graphite, a newer Rust-based editor.

- [Graphite](https://github.com/GraphiteEditor/Graphite) - 2D content-creation app for graphic design and digital art, with a node-based procedural graphics engine, written in Rust. ![Stars](https://img.shields.io/github/stars/GraphiteEditor/Graphite?style=flat-square&label=%E2%AD%90)
- [Inkscape](https://github.com/inkscape/inkscape) - Vector graphics editor. Official development is on GitLab, not on this GitHub repository, which last saw a push on 2022-03-03, and GitHub reports no licence file, so read the official tree before you use it. Stale: last push 2022-03-03, more than 12 months before 2026-11-30. ![Stars](https://img.shields.io/github/stars/inkscape/inkscape?style=flat-square&label=%E2%AD%90)

## Video

Non-linear and multitrack video editors. Olive's last recorded push in this snapshot was on 2024-12-05, so check the project before you rely on it.

- [CutVoke](https://github.com/frankShan001/CutVoke) - Local-first desktop video editor where AI agents and people edit the same multitrack timeline over MCP. Preview release; source is MIT, desktop packages bundle GPLv3 FFmpeg. ![Stars](https://img.shields.io/github/stars/frankShan001/CutVoke?style=flat-square&label=%E2%AD%90)
- [Flowblade](https://github.com/jliljebl/flowblade) - Multitrack video editor for Linux. ![Stars](https://img.shields.io/github/stars/jliljebl/flowblade?style=flat-square&label=%E2%AD%90)
- [Kdenlive](https://github.com/KDE/kdenlive) - Video editor based on the MLT framework and KDE Frameworks. ![Stars](https://img.shields.io/github/stars/KDE/kdenlive?style=flat-square&label=%E2%AD%90)
- [Olive](https://github.com/olive-editor/olive) - Non-linear video editor. This snapshot last saw a push on 2024-12-05. Stale: last push 2024-12-05, more than 12 months before 2026-11-30. ![Stars](https://img.shields.io/github/stars/olive-editor/olive?style=flat-square&label=%E2%AD%90)
- [OpenShot](https://github.com/OpenShot/openshot-qt) - Cross-platform video editor. GitHub reports no standard SPDX licence, so read the repository, including any licence files in the tree, before you use it. ![Stars](https://img.shields.io/github/stars/OpenShot/openshot-qt?style=flat-square&label=%E2%AD%90)
- [Shotcut](https://github.com/mltframework/shotcut) - Cross-platform video editor built with Qt and the MLT framework. ![Stars](https://img.shields.io/github/stars/mltframework/shotcut?style=flat-square&label=%E2%AD%90)

## Motion and compositing

Node-based and 2D motion-graphics tools. Blender, listed under 3D and CAD, is also widely used for compositing.

- [Friction](https://github.com/friction2d/friction) - Open-source motion graphics tool for 2D animation and compositing. ![Stars](https://img.shields.io/github/stars/friction2d/friction?style=flat-square&label=%E2%AD%90)
- [Natron](https://github.com/NatronGitHub/Natron) - Node-graph video compositing software. This snapshot last saw a push on 2026-07-24. ![Stars](https://img.shields.io/github/stars/NatronGitHub/Natron?style=flat-square&label=%E2%AD%90)

## Animation

2D and stop-motion animation apps, including Synfig Studio, OpenToonz, Pencil2D and Tahoma2D.

- [OpenToonz](https://github.com/opentoonz/opentoonz) - 2D animation software used for digital cut-out and traditional workflows. GitHub reports no standard SPDX licence, so read the repository, including any licence files in the tree, before you use it. ![Stars](https://img.shields.io/github/stars/opentoonz/opentoonz?style=flat-square&label=%E2%AD%90)
- [Pencil2D](https://github.com/pencil2d/pencil) - Easy, cross-platform tool for hand-drawn 2D animation. ![Stars](https://img.shields.io/github/stars/pencil2d/pencil?style=flat-square&label=%E2%AD%90)
- [Synfig Studio](https://github.com/synfig/synfig) - Official source tree for Synfig Studio, a 2D animation app. ![Stars](https://img.shields.io/github/stars/synfig/synfig?style=flat-square&label=%E2%AD%90)
- [Tahoma2D](https://github.com/tahoma2d/tahoma2d) - 2D and stop-motion animation software. GitHub reports no standard SPDX licence, so read the repository, including any licence files in the tree, before you use it. ![Stars](https://img.shields.io/github/stars/tahoma2d/tahoma2d?style=flat-square&label=%E2%AD%90)

## 3D and CAD

3D creation, parametric CAD, mesh processing, texture painting and procedural 3D worlds, including 3D models built from OpenStreetMap data and a live 3D view of a Home Assistant home. Blender's GitHub tree is an official mirror of the upstream source.

- [3DWorld](https://github.com/fegennari/3DWorld) - Procedural 3D game engine in C++ and OpenGL that generates terrain, cities, buildings and a universe, with physics simulation. ![Stars](https://img.shields.io/github/stars/fegennari/3DWorld?style=flat-square&label=%E2%AD%90)
- [ArmorPaint](https://github.com/armory3d/armorpaint) - 3D PBR texture painting tool. GitHub reports no standard SPDX licence, so read the repository, including any licence files in the tree, before you use it. ![Stars](https://img.shields.io/github/stars/armory3d/armorpaint?style=flat-square&label=%E2%AD%90)
- [Blender](https://github.com/blender/blender) - Official GitHub mirror of Blender, the 3D creation suite, also widely used for motion graphics and compositing. GitHub reports no standard SPDX licence, so read the repository, including any licence files in the tree, before you use it. ![Stars](https://img.shields.io/github/stars/blender/blender?style=flat-square&label=%E2%AD%90)
- [FreeCAD](https://github.com/FreeCAD/FreeCAD) - Official source tree of FreeCAD, a multiplatform parametric 3D modeller. ![Stars](https://img.shields.io/github/stars/FreeCAD/FreeCAD?style=flat-square&label=%E2%AD%90)
- [Homescape](https://github.com/muratozturkdev/homescape) - Shows a Home Assistant home as a live, interactive 3D dollhouse in the browser, kept in sync with its lights, doors, sensors and people. Runs fully locally with no cloud, and every 3D object is generated by code rather than loaded from model files. GPL-3.0. The repository was created on 2026-11-07, so it is very new. ![Stars](https://img.shields.io/github/stars/muratozturkdev/homescape?style=flat-square&label=%E2%AD%90)
- [MeshLab](https://github.com/cnr-isti-vclab/meshlab) - Open-source system for processing and editing 3D triangular meshes. This snapshot last saw a push on 2026-07-24. ![Stars](https://img.shields.io/github/stars/cnr-isti-vclab/meshlab?style=flat-square&label=%E2%AD%90)
- [OpenSCAD](https://github.com/openscad/openscad) - Solid 3D CAD modeller that builds geometry from a textual description. GitHub reports no standard SPDX licence, so read the repository, including any licence files in the tree, before you use it. ![Stars](https://img.shields.io/github/stars/openscad/openscad?style=flat-square&label=%E2%AD%90)
- [OSM2World](https://github.com/tordanik/OSM2World) - Turns OpenStreetMap data into 3D world models, exported as glTF/glb, OBJ, POV-Ray or 3D Tiles, with a desktop viewer, command line and Java library. ![Stars](https://img.shields.io/github/stars/tordanik/OSM2World?style=flat-square&label=%E2%AD%90)

## Audio

Digital audio workstations and audio editors. Ardour's GitHub tree is a mirror of the official source.

- [Ardour](https://github.com/Ardour/ardour) - Digital audio workstation. This GitHub repository is a mirror of the official Ardour source. GitHub reports no standard SPDX licence, so read the repository, including any licence files in the tree, before you use it. ![Stars](https://img.shields.io/github/stars/Ardour/ardour?style=flat-square&label=%E2%AD%90)
- [Audacity](https://github.com/audacity/audacity) - Cross-platform audio editor and recorder. GitHub reports no standard SPDX licence, so read the repository, including any licence files in the tree, before you use it. ![Stars](https://img.shields.io/github/stars/audacity/audacity?style=flat-square&label=%E2%AD%90)
- [LMMS](https://github.com/LMMS/lmms) - Cross-platform music production software, including a pattern-based workflow and a piano roll. ![Stars](https://img.shields.io/github/stars/LMMS/lmms?style=flat-square&label=%E2%AD%90)

## Layout and documents

Desktop publishing, office documents and markup-based typesetting. LibreOffice and Scribus are listed via their GitHub mirrors; submit patches upstream.

- [LibreOffice](https://github.com/LibreOffice/core) - Read-only GitHub mirror of the LibreOffice core tree. Pull requests go to Gerrit, not this repository. ![Stars](https://img.shields.io/github/stars/LibreOffice/core?style=flat-square&label=%E2%AD%90)
- [Scribus](https://github.com/scribusproject/scribus) - Desktop publishing app. This GitHub repository is a community mirror of the official Scribus source; submit bugs and patches upstream. GitHub reports no standard SPDX licence, so read the repository, including any licence files in the tree, before you use it. ![Stars](https://img.shields.io/github/stars/scribusproject/scribus?style=flat-square&label=%E2%AD%90)
- [Typst](https://github.com/typst/typst) - Markup-based typesetting system for writing and laying out documents. ![Stars](https://img.shields.io/github/stars/typst/typst?style=flat-square&label=%E2%AD%90)

## Interface design

Open-source interface design and prototyping. FigCraft, in the Craft App Suite above, is another tool in this area.

- [OpenDesign](https://github.com/nexu-io/open-design) - A collaborative, local-first AI design-agent workspace for motion, prototypes, websites, apps, dashboards, presentations, images and video. It can use a coding agent you already have, or OpenDesign Cloud. Apache-2.0. The project also offers optional paid OpenDesign Go credits for hosted models. ![Stars](https://img.shields.io/github/stars/nexu-io/open-design?style=flat-square&label=%E2%AD%90)
- [Penpot](https://github.com/penpot/penpot) - Open-source design and prototyping platform for product teams, with a web-based interface. ![Stars](https://img.shields.io/github/stars/penpot/penpot?style=flat-square&label=%E2%AD%90)

## PDF

PDF editors, converters and page-arrangement tools. PdfCraft, in the Craft App Suite above, is another PDF reader and editor.

- [PDF Arranger](https://github.com/pdfarranger/pdfarranger) - Small GTK app for merging, splitting, rotating, cropping and rearranging PDF pages. ![Stars](https://img.shields.io/github/stars/pdfarranger/pdfarranger?style=flat-square&label=%E2%AD%90)
- [Stirling PDF](https://github.com/Stirling-Tools/Stirling-PDF) - Self-hostable app for editing, converting and inspecting PDFs in a browser. GitHub reports no standard SPDX licence, so read the repository, including any licence files in the tree, before you use it. ![Stars](https://img.shields.io/github/stars/Stirling-Tools/Stirling-PDF?style=flat-square&label=%E2%AD%90)

## Related lists

Other lists in the Awesome Craft series:

- [Awesome Craft](https://github.com/EdisonTKPcom/Awesome-Craft) - A curated list of open-source, self-hostable alternatives to popular SaaS tools.
- [Awesome Craft 3DPrinting](https://github.com/EdisonTKPcom/Awesome-Craft-3DPrinting) - A curated list of open-source 3D printing tools, including slicers, firmware, printer hosts, CAD and model tools, mesh repair, printer designs, resin tools and AI print-failure detection.
- [Awesome Craft Agents](https://github.com/EdisonTKPcom/Awesome-Craft-Agents) - A curated list of open-source chat apps, coding agents, self-hosted agent bots, workflow automation and image-generation UIs.
- [Awesome Craft AI](https://github.com/EdisonTKPcom/Awesome-Craft-AI) - A curated list of open-source, self-hostable AI runtimes, servers, Hugging Face libraries and related infrastructure.
- [Awesome Craft AWS](https://github.com/EdisonTKPcom/Awesome-Craft-AWS) - A curated list of open-source tools for Amazon Web Services, including official SDKs and CLIs, infrastructure as code, local emulators, EKS and container tools, serverless frameworks, AI tooling, cost and FinOps utilities, security posture tools and learning material.
- [Awesome Craft Azure](https://github.com/EdisonTKPcom/Awesome-Craft-Azure) - A curated list of open-source Azure tools, including official SDKs and CLIs, Bicep and other infrastructure as code, Functions and Container Apps tooling, local emulators, AKS and cloud-native tools, Azure AI samples, cost and governance, and security posture tools.
- [Awesome Craft Bitcoin](https://github.com/EdisonTKPcom/Awesome-Craft-Bitcoin) - A curated list of open-source Bitcoin full nodes, Lightning implementations, wallets, libraries, explorers, hardware-wallet firmware and self-hosted node operating systems.
- [Awesome Craft BSC](https://github.com/EdisonTKPcom/Awesome-Craft-BSC) - A curated list of verified open-source clients, SDKs, dev tools and protocol code for BNB Smart Chain and opBNB.
- [Awesome Craft Canva](https://github.com/EdisonTKPcom/Awesome-Craft-Canva) - A curated list of open-source tools in the Canva ecosystem, including official Apps SDK and Connect API starter kits, Canva CLI and n8n tooling, agent skills and MCP clients, community Connect API integrations, and open-source design editors, canvas libraries and programmatic graphics tools.
- [Awesome Craft ClickUp](https://github.com/EdisonTKPcom/Awesome-Craft-ClickUp) - A curated list of open-source ClickUp tools, including API clients, CLIs, MCP servers and self-hosted project-management alternatives.
- [Awesome Craft CodeGen](https://github.com/EdisonTKPcom/Awesome-Craft-CodeGen) - A curated list of open-source code-generation tools, including open code models, DeepSeek models and tooling, coding harnesses, app and UI generators, IDE assistants, review and test generators, local serving, benchmarks and prompt collections.
- [Awesome Craft Copilot](https://github.com/EdisonTKPcom/Awesome-Craft-Copilot) - A curated list of open-source tools for Microsoft 365 Copilot, including the Agents Toolkit, declarative agents, Copilot Studio, Graph connectors, the Agents SDK, samples and prompt libraries.
- [Awesome Craft CUDA](https://github.com/EdisonTKPcom/Awesome-Craft-CUDA) - A curated list of open-source CUDA learning material, kernel libraries, tooling and portability projects.
- [Awesome Craft Cybersecurity](https://github.com/EdisonTKPcom/Awesome-Craft-Cybersecurity) - A curated list of open-source cybersecurity tools, including recon and scanning, web app testing, vulnerability and secrets scanning, SIEM and detection, network monitoring and IDS, cloud and container security, forensics, threat intelligence and AI security.
- [Awesome Craft Databricks](https://github.com/EdisonTKPcom/Awesome-Craft-Databricks) - A curated list of open-source tools in the Databricks ecosystem, including Apache Spark and Delta Lake, Unity Catalog, MLflow, Mosaic training libraries, official SDKs and CLIs, SQL connectors, Terraform and dbt tooling, Databricks Labs utilities, and lakehouse interop projects.
- [Awesome Craft DeepSeek](https://github.com/EdisonTKPcom/Awesome-Craft-DeepSeek) - A curated list of official DeepSeek repositories and open-source harnesses, serving engines, eval tools and fine-tuning stacks that work with DeepSeek models.
- [Awesome Craft DesignSystem](https://github.com/EdisonTKPcom/Awesome-Craft-DesignSystem) - A curated list of open-source design-system tools, including design editors and Figma alternatives, component libraries, company design systems, design tokens, documentation workshops, Figma API and MCP tools, AI design-to-code agents and accessibility linters.
- [Awesome Craft DevOps](https://github.com/EdisonTKPcom/Awesome-Craft-DevOps) - A curated list of open-source, self-hostable alternatives to popular DevOps and hosting SaaS tools.
- [Awesome Craft DNA](https://github.com/EdisonTKPcom/Awesome-Craft-DNA) - A curated list of open-source tools for DNA, genomics and synthetic biology.
- [Awesome Craft Dynamics365](https://github.com/EdisonTKPcom/Awesome-Craft-Dynamics365) - A curated list of open-source tools for Microsoft Dynamics 365, Dataverse and Power Platform, including admin toolboxes, PCF controls, CLI and ALM, SDKs, testing, starter kits and data migration.
- [Awesome Craft Ethereum](https://github.com/EdisonTKPcom/Awesome-Craft-Ethereum) - A curated list of verified open-source Ethereum clients, SDKs, dev frameworks, wallets and security tools.
- [Awesome Craft EV](https://github.com/EdisonTKPcom/Awesome-Craft-EV) - A curated list of open-source software and hardware for electric vehicles and charging.
- [Awesome Craft GCP](https://github.com/EdisonTKPcom/Awesome-Craft-GCP) - A curated list of open-source tools for Google Cloud, including official client libraries, Terraform and Pulumi providers, the Cloud Foundation Toolkit, GKE and container tools, local emulators, Functions Framework and Cloud Run samples, data and BigQuery tools, Vertex AI and MCP tooling, security and FinOps utilities and learning material.
- [Awesome Craft Gemini](https://github.com/EdisonTKPcom/Awesome-Craft-Gemini) - A curated list of open-source tools around Google Gemini and NotebookLM, including official CLIs and SDKs, cookbooks, the Agent Development Kit, NotebookLM alternatives, podcast generators and unofficial NotebookLM tooling.
- [Awesome Craft GitHub](https://github.com/EdisonTKPcom/Awesome-Craft-GitHub) - A curated list of open-source tools for GitHub and GitHub Copilot, including the gh CLI and extensions, GitHub Actions, Octokit SDKs, the GitHub MCP server, Copilot SDK and CLI, prompt collections, Copilot alternatives, Probot apps, self-hosted runners and GitHub Pages tooling.
- [Awesome Craft GTA6](https://github.com/EdisonTKPcom/Awesome-Craft-GTA6) - A curated list of open-source tools around Grand Theft Auto, centred on the GTA V and RAGE-engine ecosystem that later GTA VI PC tooling may build on, including script hooks and SDKs, FiveM and roleplay frameworks, RAGE asset tools, map and data projects, loaders and learning material.
- [Awesome Craft Hardware](https://github.com/EdisonTKPcom/Awesome-Craft-Hardware) - A curated list of open-source tools for PCB, FPGA, ASIC and chip design.
- [Awesome Craft HomeRobot](https://github.com/EdisonTKPcom/Awesome-Craft-HomeRobot) - A curated list of open-source home robots, centred on robot vacuums, including open vacuum builds, cloud-free firmware and local control for vacuums you own, Home Assistant integrations and map cards, ROS 2 home navigation, mobile manipulators and lawn-mower robots.
- [Awesome Craft Hyperliquid](https://github.com/EdisonTKPcom/Awesome-Craft-Hyperliquid) - A curated list of verified open-source SDKs, node tools, analytics and community libraries for the Hyperliquid ecosystem.
- [Awesome Craft Hyperloop](https://github.com/EdisonTKPcom/Awesome-Craft-Hyperloop) - A curated list of open-source hyperloop student-pod software, control and BMS firmware, levitation and propulsion models, and related simulation tools.
- [Awesome Craft ImageGen](https://github.com/EdisonTKPcom/Awesome-Craft-ImageGen) - A curated list of open-source image generation tools, including open models, local UIs, libraries, LoRA trainers, ControlNet and editing, upscaling, ComfyUI node packs, and serving and acceleration.
- [Awesome Craft Jarvis](https://github.com/EdisonTKPcom/Awesome-Craft-Jarvis) - A curated list of open-source tools to run a personal JARVIS-style AI assistant locally, including dashboards, agent runtimes, voice, MCP connections and memory.
- [Awesome Craft macOS](https://github.com/EdisonTKPcom/Awesome-Craft-macOS) - A curated list of open-source macOS apps and tools, including window managers, menu bar utilities, launchers, package managers, terminals, system utilities, media tools, virtualization, Swift development and privacy tools.
- [Awesome Craft Malaysia](https://github.com/EdisonTKPcom/Awesome-Craft-Malaysia) - A curated list of open-source tools useful to Malaysian SMEs, with verified MyInvois support called out separately.
- [Awesome Craft Mars](https://github.com/EdisonTKPcom/Awesome-Craft-Mars) - A curated list of open-source tools and open data for Mars missions and settlement planning.
- [Awesome Craft Microsoft365](https://github.com/EdisonTKPcom/Awesome-Craft-Microsoft365) - A curated list of open-source tools for Microsoft 365, including Microsoft Graph SDKs and CLIs, PnP libraries, SharePoint Framework samples and tools, Teams and Office add-in tooling, Entra and Exchange admin and security-assessment tools, and learning resources.
- [Awesome Craft Monday](https://github.com/EdisonTKPcom/Awesome-Craft-Monday) - A curated list of open-source monday.com tools, including official SDKs and CLIs, the apps framework and examples, MCP servers, integrations, and self-hosted board and project-management alternatives.
- [Awesome Craft Neuralink](https://github.com/EdisonTKPcom/Awesome-Craft-Neuralink) - A curated list of open-source tools adjacent to intracortical brain-computer interfaces, including spike sorting, neural decoding, data standards and open recording hardware.
- [Awesome Craft Neuro](https://github.com/EdisonTKPcom/Awesome-Craft-Neuro) - A curated list of open-source tools for brain-computer interfaces, electrophysiology and neurotechnology.
- [Awesome Craft Notion](https://github.com/EdisonTKPcom/Awesome-Craft-Notion) - A curated list of open-source Notion tools, including official SDKs, MCP servers, exporters, renderers and self-hosted wiki and workspace alternatives.
- [Awesome Craft PersonalFinance](https://github.com/EdisonTKPcom/Awesome-Craft-PersonalFinance) - A curated list of open-source personal-finance tools, including budgeting and money trackers, plain-text and double-entry bookkeeping, investment and portfolio trackers, mortgage and housing calculators, shared expenses, tax helpers and rental management.
- [Awesome Craft QuantumComputing](https://github.com/EdisonTKPcom/Awesome-Craft-QuantumComputing) - A curated list of open-source quantum computing tools, including SDKs, simulators, compilers, error-correction libraries, quantum chemistry packages and learning repositories.
- [Awesome Craft Robotics](https://github.com/EdisonTKPcom/Awesome-Craft-Robotics) - A curated list of open-source robotics software and hardware, including Microduck, Unitree SDKs, open humanoids, arms, simulation and middleware.
- [Awesome Craft Salesforce](https://github.com/EdisonTKPcom/Awesome-Craft-Salesforce) - A curated list of open-source tools for Salesforce development, including CLI and DX tools, Lightning Web Components, Apex frameworks, DevOps and CI, data tools, client libraries and AI integrations.
- [Awesome Craft SAP](https://github.com/EdisonTKPcom/Awesome-Craft-SAP) - A curated list of open-source tools for SAP landscapes, including ABAP tooling, CAP plugins, OpenUI5 and Fiori tools, BTP SDKs, connectors, testing, CI/CD and community samples.
- [Awesome Craft SecondBrain](https://github.com/EdisonTKPcom/Awesome-Craft-SecondBrain) - A curated list of open-source tools for a personal second brain, including knowledge apps, LLM memory layers, RAG over notes, capture tools, MCP servers and knowledge graphs.
- [Awesome Craft Solana](https://github.com/EdisonTKPcom/Awesome-Craft-Solana) - A curated list of verified open-source Solana clients, SDKs, frameworks, explorers and program libraries.
- [Awesome Craft Space](https://github.com/EdisonTKPcom/Awesome-Craft-Space) - A curated list of open-source tools for spaceflight and rockets, covering orbit simulation, telemetry, launch data and more.
- [Awesome Craft Spark](https://github.com/EdisonTKPcom/Awesome-Craft-Spark) - A curated list of open-source natural-language prompt-to-app builders in the spirit of the retired GitHub Spark, including local and in-browser builders, self-hosted builder platforms, artifact and UI generators, archived legacy generators, and the sandboxes and runtimes they run on.
- [Awesome Craft Starlink](https://github.com/EdisonTKPcom/Awesome-Craft-Starlink) - A curated list of open-source tools for Starlink and other LEO satellite internet systems.
- [Awesome Craft Steam](https://github.com/EdisonTKPcom/Awesome-Craft-Steam) - A curated list of open-source tools around the Steam platform and PC gaming, including Proton and Wine compatibility, Steam Deck and SteamOS, library tools, Steamworks wrappers, the Steam Web API, dedicated servers, workshop modding and overlays.
- [Awesome Craft UFO](https://github.com/EdisonTKPcom/Awesome-Craft-UFO) - A curated list of open-source tools for sky observation and UAP-related data work, including all-sky cameras, meteor and fireball detection, aircraft and satellite identification, and planetarium software.
- [Awesome Craft Video](https://github.com/EdisonTKPcom/Awesome-Craft-Video) - A curated list of open-source video-making tools, including programmatic video, short-video automation, captions, FFmpeg tooling, cutting and assembly, screen recording and motion-graphics runtimes.
- [Awesome Craft VideoGen](https://github.com/EdisonTKPcom/Awesome-Craft-VideoGen) - A curated list of open-source video generation tools, including open text-to-video and image-to-video models, portrait animation, ComfyUI video workflows, video LoRA training, interpolation and upscaling, acceleration and evaluation.
- [Awesome Craft Web3](https://github.com/EdisonTKPcom/Awesome-Craft-Web3) - A curated list of open-source DEX protocol code, self-custody software, indexers, frameworks and Blockchain infrastructure.


## Star history

[![Star History Chart](https://api.star-history.com/chart?repos=EdisonTKPcom/Awesome-Craft-Creative&amp;type=Date)](https://www.star-history.com/#EdisonTKPcom/Awesome-Craft-Creative&Date)

## Contributing

Contributions welcome! Read the [contribution guidelines](contributing.md) first.

<div align="center">

If this list helped you find a tool, give it a ⭐ so others can find it.

</div>
