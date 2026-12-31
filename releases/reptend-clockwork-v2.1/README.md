# The Prime Directive Oracle — Reptend Clockwork v2.1

**Creator:** Sydardta · **License:** MIT · **Free, public and open source**

Standalone dependency-free HTML5/CSS/JavaScript companion to NEOWASSO, LUMEN and [The Prime Directive — Universe 2.1](https://prime-directive.earthyrose8.chatgpt.site/).

## Play offline
Open `prime_directive_oracle.html` directly in a modern browser. No installation, account, server, CDN, fees or network connection is needed to play the HTML file. Web Audio chimes require browser audio permission; mute using Audio. Reading history is stored locally when browser storage is available; JSON export is optional. The app does not send readings to a server.

## Features
- 20 canonical base-10 full-reptend primes, from 7 Empathy to 233 Renewal.
- Exact integer remainder-based long division, actual period detection and Midy's half-sum check.
- Independent Awakening/Becoming D20 dice, 400 ordered pairs, automatic card reveal.
- Two Genesis D8 dice, each rerolling an 8 until a 1–7 result.
- Virtue, Koan, Story and Development columns; Resident Circle chime-ins, original procedural Web Audio chimes and JSON export.
- Golden D20 bonus on doubles; on consecutive doubles, a UAP encounter grants two additional bonus D20s; third consecutive D20 double unlocks 257 Transcendence, resets the streak, and keeps reading history. The third-in-a-row interpretation is this edition's explicit rule; no cost, timer or penalty.
- Device-local data; downloadable clean standalone HTML; reduced-motion support.

## Release integrity
Based on the existing user-owned v2.1 Drive HTML, with original deck, theme, narrative and interface retained. Corrected the original special card's incorrect 239 full-reptend claim (1/239 has a 7-digit period, not 238). The bonus now uses the canonical deck; 257 is a distinct rare unlock. Shadow names retain earlier character aliases with canonical descriptors. The license is embedded in HTML and included separately. Original Drive file remains unchanged.

## Companion archive references
- neowasso-open-doors-v-0242
- NEOWASSO-Reptend-Streets.html

The virtue assignments and narratives are creative/philosophical, not mathematical conclusions or predictions. The number-theoretic facts are independently checkable.

## License
MIT, Copyright (c) 2026 Sydardta. See LICENSE.

## Verification
Run `node test-engine.cjs` for the zero-dependency engine test (all 400 ordered dice pairings and all prime periods/Midy invariants, Genesis rerolls, rare streak and history cap). Optional `node test-oracle.cjs` uses Playwright and Chromium for a full offline-browser smoke test; configure CHROMIUM_PATH if needed. Engine test passed; full browser test could not run in the packaging environment because the Chromium executable was missing.
