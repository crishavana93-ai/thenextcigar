# TNC reel engines

Moved here from Claude's temporary workspace on 15 Dec 2026, so no reel depends on a folder that can be wiped. Scripts, templates and fonts only. Footage (Pexels mp4), voice files and rendered frames are not in git.

| Folder | What it builds | Used for |
|---|---|---|
| `documentary-r7-same-names/` | China Part 3 style: transparent overlay (overlay.html) over footage, maps, document cards, counters, word-synced captions | R7 "Same names. Two owners." (14 Dec). **Start new documentary reels from this folder.** It holds the shared libraries (d3, topojson, countries.js, fonts). |
| `documentary-china2b/` | The original "Who Really Owns Cuban Cigars?" (China Part 2/3) build: timeline.py, build.py, overlay.html | Reference only. It expects d3, topojson and fonts next to it: copy them from the R7 folder. |
| `dark-poster-r1-r2-r8/` | Navy poster engine (gen_r1/r2/r8.py, render2.js, sfx6.py, mix6.sh, align.py) | R1 CIA, R2 bus, R8 audit. |
| `dark-poster-source/` | source.html CSS/JS the dark-poster engine is built on | Romeo y Julieta reel. |

## The documentary pipeline (R7)
1. Write the script (≤ ~190 words) and get it fact-checked (FACTCHECK_*.md).
2. Generate the voice: Higgsfield text2speech_v2, ElevenLabs variant, Arthur (voice_id 30fc8796-ceb6-4a66-b3a7-4a145ef7f346). **Ask Cris first:** about 2.5 credits.
3. `pause.py 0.42` shortens long pauses, then ffmpeg `atempo=1.08` → `vo/vo_full.wav`. Target about 85 s.
4. `al7.py` aligns words with faster-whisper → `vo/timing.json`.
5. `timeline.py` maps shots to sentence and word times → `timeline.json`. `pv.js <t> <t>…` renders preview stills; check a contact sheet.
6. `build.py` renders overlay frames (Playwright), mixes the voice with the clock and score beds (loudnorm −14 LUFS), and composites the footage. Then delete the `ov/` frames.
7. Run an independent fact-check of the final caption and on-screen text before calling it ready.
