#!/usr/bin/env python3
import csv
import urllib.parse as U
from pathlib import Path

ROOT = Path(__file__).resolve().parent
S = {
    r[0]: dict(stars=int(r[1]), forks=int(r[2]), lic=r[3], lang=r[4], push=r[5])
    for r in csv.reader((ROOT / "stats.tsv").open(), delimiter="\t")
}
LICNAME = {"NOASSERTION": "Custom", "none": "None", "OTHER": "Custom"}
AS = "2026-11-15"
ACTIVE_SINCE = "2026-10-16"
NO_SPDX = "GitHub reports no standard SPDX licence, so read the repository, including any licence files in the tree, before you use it."
NO_LIC = "GitHub reports no licence file, so read the repository before you use it."

C = [
    (
        "Craft App Suite",
        "apps",
        [
            ("AniCraft", "storytold/anicraft", "2D animation editor in the Craft App Suite, written from scratch in Rust."),
            ("ArtCraft", "storytold/artcraft", "Crafting engine for artists, designers and filmmakers, and the namesake of the suite."),
            ("CADCraft", "storytold/cadcraft", "CAD design and drafting app. The repository describes itself as a clean-room application in Rust."),
            ("DeckCraft", "storytold/deckcraft", "Presentation and slide app. The repository describes itself as a clean-room reimplementation in Rust."),
            ("DesignCraft", "storytold/designcraft", "Page and layout design editor, written from scratch in Rust."),
            ("EffectCraft", "storytold/effectcraft", "Motion graphics and compositing tool, written from scratch in Rust. See the Start here for video note above."),
            ("FigCraft", "storytold/figcraft", "Interface design and prototyping app. The repository describes itself as a clean-room reimplementation of collaborative design workflows."),
            ("FilmCraft", "storytold/filmcraft", "Nonlinear video editor, written from scratch in Rust. See the Start here for video note above."),
            ("GridCraft", "storytold/gridcraft", "Spreadsheet app. The repository describes itself as a clean-room spreadsheet in Rust."),
            ("LightCraft", "storytold/lightcraft", "Non-destructive photo editor, written from scratch in Rust."),
            ("MaterialCraft", "storytold/materialcraft", "Node-based material designer, written from scratch in Rust."),
            ("PdfCraft", "storytold/pdfcraft", "PDF reader and editor, written from scratch in Rust."),
            ("PhotoCraft", "storytold/photocraft", "Photo editor, written from scratch in Rust."),
            ("SoundCraft", "storytold/soundcraft", "Digital audio workstation. The repository describes itself as a clean-room DAW in Rust."),
            ("TextureCraft", "storytold/texturecraft", "3D texture painting tool, written from scratch in Rust."),
            ("VectorCraft", "storytold/vectorcraft", "Vector art tool, written from scratch in Rust."),
            ("WordCraft", "storytold/wordcraft", "Word processor. The repository describes itself as a clean-room word processor in Rust."),
        ],
    ),
    (
        "Craft App Suite",
        "shared",
        [
            ("Craft AI Integrations", "storytold/craft-ai-integrations", "AI layer for the Craft apps, covering providers, API keys and client widgets. The repository describes itself as a first draft."),
            ("Craft Anything", "storytold/craft-anything", "Guide and tooling for understanding how existing software works and crafting your own."),
            ("Craft Extensions", "storytold/craft-extensions", "Shared themes, plug-ins and an on-disk store for the suite. The repository describes the contract as provisional."),
            ("Craft Fonts", "storytold/craft-fonts", "Shared fonts for the Craft apps."),
            ("Craft i18n", "storytold/craft-i18n", "Shared translation catalogues and checks for the Craft apps."),
            ("Craft Launcher", "storytold/craft-launcher", "App launcher for the Craft App Suite."),
            ("Craft Libs", "storytold/craft-libs", "Shared Rust libraries used by the Craft apps."),
            ("Craft Skills", "storytold/craft-skills", "Corpus of agent skills for developing and using the Craft apps. " + NO_LIC),
            ("Craft Wiki", "storytold/craft-wiki", "Documentation wiki for ArtCraft and the Craft apps. " + NO_LIC),
        ],
    ),
    (
        "Photo and raster",
        None,
        [
            ("darktable", "darktable-org/darktable", "Photography workflow app and raw developer."),
            ("GIMP", "GNOME/gimp", "Raster image editor. This GitHub repository is a read-only mirror of the official GNOME GitLab tree. " + NO_SPDX),
            ("Krita", "KDE/krita", "Digital painting and illustration app, built on KDE and Qt."),
            ("MyPaint", "mypaint/mypaint", "Painting app designed for graphics tablets, with a simple interface and a focus on brushes."),
            ("Pinta", "PintaProject/Pinta", "Simple GTK painting and image-editing program."),
            ("RawTherapee", "Beep6581/RawTherapee", "Cross-platform raw photo processing program."),
        ],
    ),
    (
        "Vector",
        None,
        [
            ("Graphite", "GraphiteEditor/Graphite", "2D content-creation app for graphic design and digital art, with a node-based procedural graphics engine, written in Rust."),
            ("Inkscape", "inkscape/inkscape", "Vector graphics editor. Official development is on GitLab, not on this GitHub repository, which last saw a push on 2022-03-03, and GitHub reports no licence file, so read the official tree before you use it."),
        ],
    ),
    (
        "Video",
        None,
        [
            ("Flowblade", "jliljebl/flowblade", "Multitrack video editor for Linux."),
            ("Kdenlive", "KDE/kdenlive", "Video editor based on the MLT framework and KDE Frameworks."),
            ("Olive", "olive-editor/olive", "Non-linear video editor. This snapshot last saw a push on 2024-12-05."),
            ("OpenShot", "OpenShot/openshot-qt", "Cross-platform video editor. " + NO_SPDX),
            ("Shotcut", "mltframework/shotcut", "Cross-platform video editor built with Qt and the MLT framework."),
        ],
    ),
    (
        "Motion and compositing",
        None,
        [
            ("Friction", "friction2d/friction", "Open-source motion graphics tool for 2D animation and compositing."),
            ("Natron", "NatronGitHub/Natron", "Node-graph video compositing software. This snapshot last saw a push on 2026-07-24."),
        ],
    ),
    (
        "Animation",
        None,
        [
            ("OpenToonz", "opentoonz/opentoonz", "2D animation software used for digital cut-out and traditional workflows. " + NO_SPDX),
            ("Pencil2D", "pencil2d/pencil", "Easy, cross-platform tool for hand-drawn 2D animation."),
            ("Synfig Studio", "synfig/synfig", "Official source tree for Synfig Studio, a 2D animation app."),
            ("Tahoma2D", "tahoma2d/tahoma2d", "2D and stop-motion animation software. " + NO_SPDX),
        ],
    ),
    (
        "3D and CAD",
        None,
        [
            ("3DWorld", "fegennari/3DWorld", "Procedural 3D game engine in C++ and OpenGL that generates terrain, cities, buildings and a universe, with physics simulation."),
            ("ArmorPaint", "armory3d/armorpaint", "3D PBR texture painting tool. " + NO_SPDX),
            ("Blender", "blender/blender", "Official GitHub mirror of Blender, the 3D creation suite, also widely used for motion graphics and compositing. " + NO_SPDX),
            ("FreeCAD", "FreeCAD/FreeCAD", "Official source tree of FreeCAD, a multiplatform parametric 3D modeller."),
            ("Homescape", "muratozturkdev/homescape", "Shows a Home Assistant home as a live, interactive 3D dollhouse in the browser, kept in sync with its lights, doors, sensors and people. Runs fully locally with no cloud, and every 3D object is generated by code rather than loaded from model files. GPL-3.0. The repository was created on 2026-11-07, so it is very new."),
            ("MeshLab", "cnr-isti-vclab/meshlab", "Open-source system for processing and editing 3D triangular meshes. This snapshot last saw a push on 2026-07-24."),
            ("OpenSCAD", "openscad/openscad", "Solid 3D CAD modeller that builds geometry from a textual description. " + NO_SPDX),
            ("OSM2World", "tordanik/OSM2World", "Turns OpenStreetMap data into 3D world models, exported as glTF/glb, OBJ, POV-Ray or 3D Tiles, with a desktop viewer, command line and Java library."),
        ],
    ),
    (
        "Audio",
        None,
        [
            ("Ardour", "Ardour/ardour", "Digital audio workstation. This GitHub repository is a mirror of the official Ardour source. " + NO_SPDX),
            ("Audacity", "audacity/audacity", "Cross-platform audio editor and recorder. " + NO_SPDX),
            ("LMMS", "LMMS/lmms", "Cross-platform music production software, including a pattern-based workflow and a piano roll."),
        ],
    ),
    (
        "Layout and documents",
        None,
        [
            ("LibreOffice", "LibreOffice/core", "Read-only GitHub mirror of the LibreOffice core tree. Pull requests go to Gerrit, not this repository."),
            ("Scribus", "scribusproject/scribus", "Desktop publishing app. This GitHub repository is a community mirror of the official Scribus source; submit bugs and patches upstream. " + NO_SPDX),
            ("Typst", "typst/typst", "Markup-based typesetting system for writing and laying out documents."),
        ],
    ),
    (
        "Interface design",
        None,
        [
            ("OpenDesign", "nexu-io/open-design", "A collaborative, local-first AI design-agent workspace for motion, prototypes, websites, apps, dashboards, presentations, images and video. It can use a coding agent you already have, or OpenDesign Cloud. Apache-2.0. The project also offers optional paid OpenDesign Go credits for hosted models."),
            ("Penpot", "penpot/penpot", "Open-source design and prototyping platform for product teams, with a web-based interface."),
        ],
    ),
    (
        "PDF",
        None,
        [
            ("PDF Arranger", "pdfarranger/pdfarranger", "Small GTK app for merging, splitting, rotating, cropping and rearranging PDF pages."),
            ("Stirling PDF", "Stirling-Tools/Stirling-PDF", "Self-hostable app for editing, converting and inspecting PDFs in a browser. " + NO_SPDX),
        ],
    ),
]

INTRO = {
    "Craft App Suite": """The [Craft App Suite](https://github.com/storytold) is a family of open-source creative apps from storytold, the team behind ArtCraft. The apps are written from scratch in Rust and, except where noted, use the Apache-2.0 licence. Shared libraries, the launcher, translations, plug-ins, agent skills and docs live in the same organisation.

The suite is young: most of these repositories were first pushed this week. Many of the apps describe themselves as clean-room reimplementations. Check the project's maturity, tests and licence before you use one in production.

**Start here for video:** FilmCraft and EffectCraft, listed below, are the two to try first if you make video. That is a pointer to where to look in a young suite, not an endorsement of quality or a claim that they are production-ready.

""",
    "Photo and raster": "Open-source photo editors, raw developers and painting apps. GIMP's GitHub tree is a read-only mirror of the official GNOME GitLab repository.\n",
    "Vector": "Vector drawing tools, including Inkscape's official GitLab project (linked from its GitHub presence) and Graphite, a newer Rust-based editor.\n",
    "Video": "Non-linear and multitrack video editors. Olive's last recorded push in this snapshot was on 2024-12-05, so check the project before you rely on it.\n",
    "Motion and compositing": "Node-based and 2D motion-graphics tools. Blender, listed under 3D and CAD, is also widely used for compositing.\n",
    "Animation": "2D and stop-motion animation apps, including Synfig Studio, OpenToonz, Pencil2D and Tahoma2D.\n",
    "3D and CAD": "3D creation, parametric CAD, mesh processing, texture painting and procedural 3D worlds, including 3D models built from OpenStreetMap data and a live 3D view of a Home Assistant home. Blender's GitHub tree is an official mirror of the upstream source.\n",
    "Audio": "Digital audio workstations and audio editors. Ardour's GitHub tree is a mirror of the official source.\n",
    "Layout and documents": "Desktop publishing, office documents and markup-based typesetting. LibreOffice and Scribus are listed via their GitHub mirrors; submit patches upstream.\n",
    "Interface design": "Open-source interface design and prototyping. FigCraft, in the Craft App Suite above, is another tool in this area.\n",
    "PDF": "PDF editors, converters and page-arrangement tools. PdfCraft, in the Craft App Suite above, is another PDF reader and editor.\n",
}

# Unique category headings, in display order (Craft App Suite appears once).
CATS = []
seen = set()
for n, _, _ in C:
    if n not in seen:
        CATS.append(n)
        seen.add(n)

RELATED = [
    ("Awesome Craft", "Awesome-Craft", "A curated list of open-source, self-hostable alternatives to popular SaaS tools."),
    ("Awesome Craft Agents", "Awesome-Craft-Agents", "A curated list of open-source chat apps, coding agents, self-hosted agent bots, workflow automation and image-generation UIs."),
    ("Awesome Craft AI", "Awesome-Craft-AI", "A curated list of open-source, self-hostable AI runtimes, servers, Hugging Face libraries and related infrastructure."),
    ("Awesome Craft BSC", "Awesome-Craft-BSC", "A curated list of verified open-source clients, SDKs, dev tools and protocol code for BNB Smart Chain and opBNB."),
    ("Awesome Craft CUDA", "Awesome-Craft-CUDA", "A curated list of open-source CUDA learning material, kernel libraries, tooling and portability projects."),
    ("Awesome Craft DeepSeek", "Awesome-Craft-DeepSeek", "A curated list of official DeepSeek repositories and open-source harnesses, serving engines, eval tools and fine-tuning stacks that work with DeepSeek models."),
    ("Awesome Craft DevOps", "Awesome-Craft-DevOps", "A curated list of open-source, self-hostable alternatives to popular DevOps and hosting SaaS tools."),
    ("Awesome Craft DNA", "Awesome-Craft-DNA", "A curated list of open-source tools for DNA, genomics and synthetic biology."),
    ("Awesome Craft Ethereum", "Awesome-Craft-Ethereum", "A curated list of verified open-source Ethereum clients, SDKs, dev frameworks, wallets and security tools."),
    ("Awesome Craft EV", "Awesome-Craft-EV", "A curated list of open-source software and hardware for electric vehicles and charging."),
    ("Awesome Craft Hardware", "Awesome-Craft-Hardware", "A curated list of open-source tools for PCB, FPGA, ASIC and chip design."),
    ("Awesome Craft Hyperliquid", "Awesome-Craft-Hyperliquid", "A curated list of verified open-source SDKs, node tools, analytics and community libraries for the Hyperliquid ecosystem."),
    ("Awesome Craft Jarvis", "Awesome-Craft-Jarvis", "A curated list of open-source tools to run a personal JARVIS-style AI assistant locally, including dashboards, agent runtimes, voice, MCP connections and memory."),
    ("Awesome Craft Malaysia", "Awesome-Craft-Malaysia", "A curated list of open-source tools useful to Malaysian SMEs, with verified MyInvois support called out separately."),
    ("Awesome Craft Mars", "Awesome-Craft-Mars", "A curated list of open-source tools and open data for Mars missions and settlement planning."),
    ("Awesome Craft Neuro", "Awesome-Craft-Neuro", "A curated list of open-source tools for brain-computer interfaces, electrophysiology and neurotechnology."),
    ("Awesome Craft Robotics", "Awesome-Craft-Robotics", "A curated list of open-source robotics software and hardware, including Microduck, Unitree SDKs, open humanoids, arms, simulation and middleware."),
    ("Awesome Craft Solana", "Awesome-Craft-Solana", "A curated list of verified open-source Solana clients, SDKs, frameworks, explorers and program libraries."),
    ("Awesome Craft Space", "Awesome-Craft-Space", "A curated list of open-source tools for spaceflight and rockets, covering orbit simulation, telemetry, launch data and more."),
    ("Awesome Craft Starlink", "Awesome-Craft-Starlink", "A curated list of open-source tools for Starlink and other LEO satellite internet systems."),
    ("Awesome Craft Web3", "Awesome-Craft-Web3", "A curated list of open-source DEX protocol code, self-custody software, indexers, frameworks and Blockchain infrastructure."),
]


def k(n):
    if n >= 1e6:
        return f"{n/1e6:.2f}M"
    if n >= 1000:
        return f"{n/1000:.1f}k"
    return str(n)


def anchor(n):
    return n.lower().replace(",", "").replace(" ", "-")


def fact(text):
    return f'<span class="ev-fact">{text}</span>'


def estimate(text):
    return f'<span class="ev-est">{text}</span>'


def related_section():
    lines = [
        "## Related lists\n",
        "Other lists in the Awesome Craft series:\n",
    ]
    for name, repo, desc in RELATED:
        if not desc.endswith("."):
            desc += "."
        lines.append(f"- [{name}](https://github.com/EdisonTKPcom/{repo}) - {desc}")
    lines.append("")
    return "\n".join(lines) + "\n"


# Flatten unique tools; Craft App Suite is split only for rendering.
tools = []
kind = {}
for n, _, ts in C:
    for t in ts:
        tools.append(t)
        kind[t[1]] = n

missing = [t[1] for t in tools if t[1] not in S]
if missing:
    raise SystemExit(f"missing stats for: {missing}")
repos = [t[1] for t in tools]
dupes = [repo for repo in repos if repos.count(repo) > 1]
if dupes:
    raise SystemExit(f"duplicate repos: {sorted(set(dupes))}")

tot = sum(S[t[1]]["stars"] for t in tools)
forks = sum(S[t[1]]["forks"] for t in tools)
langs = sorted({S[t[1]]["lang"] for t in tools if S[t[1]]["lang"] not in ("", "none")})
active = sum(1 for t in tools if S[t[1]]["push"] >= ACTIVE_SINCE)
n_cats = len(CATS)

o = []
o.append(
    f"""<div align="center">

# Awesome Craft Creative [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

> A curated list of open-source creative apps, including the storytold Craft App Suite and tools for photo, video, animation, 3D, audio and design.

<img src="assets/craft-creative.svg" alt="Pixel-art studio with a window, an easel, a colour palette, a vector path, a waveform and a film strip, labelled CRAFT CREATIVE" width="100%">

![Tools](https://img.shields.io/badge/tools-{len(tools)}-6366f1?style=for-the-badge)
[![Categories](https://img.shields.io/badge/categories-{n_cats}-0ea5e9?style=for-the-badge)](#contents)
[![Combined stars](https://img.shields.io/badge/combined_stars-{k(tot)}-f59e0b?style=for-the-badge&logo=github)](#-leaderboard)
[![Stars](https://img.shields.io/github/stars/EdisonTKPcom/Awesome-Craft-Creative?style=for-the-badge&color=22c55e)](https://github.com/EdisonTKPcom/Awesome-Craft-Creative/stargazers)
[![Last commit](https://img.shields.io/github/last-commit/EdisonTKPcom/Awesome-Craft-Creative?style=for-the-badge&color=ec4899)](https://github.com/EdisonTKPcom/Awesome-Craft-Creative/commits/main)

</div>

Open-source tools now cover a large part of a creative studio: photo and raster editors, vector and layout apps, video editors, animation and compositing, 3D and CAD, audio workstations, and PDF tools, plus a new Rust suite from storytold. Every GitHub entry below was checked on {AS}. Check each project's licence before you ship or sell work made with it.

The featured Craft App Suite is young, and many of its apps describe themselves as clean-room reimplementations. Check maturity before production use.

## Contents
"""
)
o += ["- [Dashboard](#dashboard)"] + [f"- [{n}](#{anchor(n)})" for n in CATS]
o += [
    "- [Related lists](#related-lists)",
    "- [Star history](#star-history)",
]
o.append("\n## Dashboard\n")
o.append(
    f"""<style>
.ev-fact{{border-bottom:3px solid #0f172a;padding-bottom:1px}}
.ev-goal{{border-bottom:3px dashed #0f172a;padding-bottom:1px}}
.ev-est{{border-bottom:3px dotted #0f172a;padding-bottom:1px}}
</style>

<table>
<tr>
<td align="center"><h2>{fact(str(len(tools)))}</h2>listed projects</td>
<td align="center"><h2>{fact(str(n_cats))}</h2>categories</td>
<td align="center"><h2>{estimate(k(tot))}</h2>combined GitHub stars</td>
<td align="center"><h2>{estimate(k(forks))}</h2>combined forks</td>
<td align="center"><h2>{estimate(f"{active}/{len(tools)}")}</h2>pushed in the last 30 days</td>
<td align="center"><h2>{fact(str(len(langs)))}</h2>languages</td>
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

- Star counts for the storytold Craft App Suite repositories are {fact("FACT")} values from the GitHub REST API (`GET /repos/{{owner}}/{{repo}}`) on {AS}.
- Star counts, fork counts, licences and archived flags for the other repositories are {fact("FACT")} values from each project's public GitHub repository page on {AS}. The unauthenticated GitHub REST API was rate-limited on the machine that built this snapshot, so those pages were used instead of `GET /repos`.
- Last-push dates are {fact("FACT")} values from each repository's commits Atom feed on {AS}. Existence of every GitHub URL was checked with `git ls-remote`.
- Primary languages are {fact("FACT")} values from the shields.io GitHub linguist language badge on {AS}. Repositories with no detectable language are omitted from the language count.
- Combined stars ({estimate(k(tot))}) and combined forks ({estimate(k(forks))}) are {estimate("ESTIMATE")}s: the arithmetic sum of those per-repository FACT counts, with no weighting and no unique-user deduplication. A person who stars two projects is counted twice. The totals cover only repositories for which that field was counted.
- Pushed in the last 30 days ({estimate(f"{active}/{len(tools)}")}) is an {estimate("ESTIMATE")}: the number of listed repositories whose FACT last-push date is on or after {ACTIVE_SINCE}.
- Language and category counts, and the licence badges, are {estimate("ESTIMATE")}s of FACT fields. Star badges next to each entry update live and may differ from this snapshot.
"""
)
top = sorted(tools, key=lambda t: -S[t[1]]["stars"])[:10]
mx = S[top[0][1]]["stars"]
o.append(
    '### 🏆 Leaderboard\n\nStar counts in this table are FACT values from the snapshot. The bars are only a visual scale.\n\n<table>\n<tr><th>Rank</th><th>Project</th><th>Kind</th><th align="right">Stars</th><th></th></tr>'
)
for i, t in enumerate(top, 1):
    s = S[t[1]]["stars"]
    bar = "█" * max(1, round(s / mx * 20))
    medal = ["🥇", "🥈", "🥉"][i - 1] if i < 4 else i
    o.append(
        f'<tr><td align="center">{medal}</td><td><b>{t[0]}</b></td><td>{kind[t[1]]}</td><td align="right">{fact(k(s))}</td><td><code>{bar}</code></td></tr>'
    )
o.append("</table>\n")
o.append("\n### Stars by category\n")
o.append(
    "These category totals are ESTIMATE sums of the per-repository FACT star counts.\n\n```mermaid\npie showData\n    title Combined GitHub stars by category"
)
for n in CATS:
    sub = [t for n2, _, ts in C if n2 == n for t in ts]
    o.append(f'    "{n}" : {sum(S[t[1]]["stars"] for t in sub)}')
o.append("```\n")
lc = {}
for t in tools:
    L = LICNAME.get(S[t[1]]["lic"], S[t[1]]["lic"])
    lc[L] = lc.get(L, 0) + 1
o.append(
    "### Licences\n\n"
    + " ".join(
        f"![{L}](https://img.shields.io/badge/{U.quote(str(L).replace('-', '--'))}-{c}-64748b?style=flat-square)"
        for L, c in sorted(lc.items(), key=lambda x: -x[1])
    )
    + "\n\nThese badge counts are ESTIMATE tallies of the SPDX identifier GitHub returned for each repository. "
    + '"Custom" or "None" means GitHub could not match a standard SPDX licence. '
    + "Read each project licence before you use it commercially.\n"
)

# Render sections. Craft App Suite is one heading with two subheadings.
i = 0
while i < len(C):
    n, part, ts = C[i]
    o.append(f"## {n}\n")
    if n in INTRO:
        o.append(INTRO[n])
    while True:
        if part == "apps":
            o.append("### Apps\n")
        elif part == "shared":
            o.append("### Shared libraries and docs\n")
        for t in ts:
            desc = t[2]
            if not desc.endswith("."):
                desc += "."
            o.append(
                f"- [{t[0]}](https://github.com/{t[1]}) - {desc} ![Stars](https://img.shields.io/github/stars/{t[1]}?style=flat-square&label=%E2%AD%90)"
            )
        o.append("")
        if i + 1 < len(C) and C[i + 1][0] == n:
            i += 1
            n, part, ts = C[i]
            continue
        break
    i += 1

o.append(related_section())
o.append(
    "## Star history\n\n"
    "[![Star History Chart](https://api.star-history.com/chart?repos=EdisonTKPcom/Awesome-Craft-Creative&amp;type=Date)](https://www.star-history.com/#EdisonTKPcom/Awesome-Craft-Creative&Date)\n"
)
o.append(
    "## Contributing\n\nContributions welcome! Read the [contribution guidelines](contributing.md) first.\n\n"
    '<div align="center">\n\n'
    "If this list helped you find a tool, give it a ⭐ so others can find it.\n\n"
    "</div>\n"
)
(ROOT / "README.md").write_text("\n".join(o))
print(
    f"wrote README.md tools={len(tools)} stars={tot} "
    f"forks={forks} langs={len(langs)} active={active}/{len(tools)} cats={n_cats}"
)
for n in CATS:
    sub = [t for n2, _, ts in C if n2 == n for t in ts]
    print(f"  {n}: {len(sub)}  stars={sum(S[t[1]]['stars'] for t in sub)}")
print("languages:", ", ".join(langs))
