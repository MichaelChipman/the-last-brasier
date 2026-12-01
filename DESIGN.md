# Game Design Document — The Last Brazier

**Author:** Michael Chipman  
**Date:** November 28, 2026  
**Last Updated:** November 30, 2026  

---

## 1. Core Concept & Win/Loss Conditions
You are stranded on a shrouded island with a single **Mana Brazier**—an ancient, runed beacon that burns **Timber** to produce magical Light, while **Aether** is used to reinforce its runes or bind helper spirits. Survive **5 Nights** until rescue arrives.

- **Win Condition:** Survive the end of Night 5 with `Light > 0` (reaching Day 6 Dawn).
- **Loss Condition:** `Light` drops to `0` (or below) at the end of any night.

---

## 2. Starting State (Day 1 Dawn)
- **Day:** `1` (of `5`)
- **Light:** `50` (Max: `100`)
- **Timber:** `2`
- **Aether:** `1`
- **Brazier Level:** `1`
- **Wisps:** `0` (Max: `3`)
- **Actions per Day:** `3`
- **Game Over:** `False` (locks all actions and night resolution once `True`)

---

## 3. Day Phase (Choose 3 Actions)
Each action consumes **1 Action Point**. Once `Actions == 0`, the player triggers **Resolve Night** to advance into the Night Phase.

| Action | Cost | Effect |
| :--- | :--- | :--- |
| **Forage Timber** | None | `+2 Timber` |
| **Harvest Aether** | None | `+1 Aether` |
| **Stoke Brazier** | `2 Timber` | `+25 Light` (+5 extra per Brazier Level above 1; capped at `100`) |
| **Upgrade Brazier** | `2 Timber`, `2 Aether` | `+1 Brazier Level` (reduces Night Light drain by `5` per level above 1) |
| **Summon Wisp** | `2 Aether` | `+1 Wisp` (Max `3`). Each Wisp automatically gathers `+1 Timber` and `+1 Aether` at the start of every new day. |

---

## 4. Night Phase (Escalating Drain & Events)
Each night, darkness drains your Brazier's Light based on the current night number, minus your Brazier's upgrade protection, plus a random Night Event.

### Base Night Drain
- **Night 1:** `-20 Light`
- **Night 2:** `-30 Light`
- **Night 3:** `-40 Light`
- **Night 4:** `-50 Light`
- **Night 5:** `-60 Light`

### Random Night Events (1 Rolled Per Night)
- **Calm Night (40%):** No extra effect (`0` drain modifier).
- **Clear Sky (20%):** Starlight steadies the flame (`-5` drain).
- **Howling Gale (25%):** Fierce winds whip the brazier (`+10` drain).
- **Shadow Beast (15%):** Darkness surges (`+15` drain, reduced to `+5` if Brazier Level is `2+`).

*(Final Night Drain is always at least `5` Light.)*

---

## 5. Visuals, Atmosphere & Audio

### Visuals & Dynamic Lighting
- **Shrouded Island Backdrop:** The island is visible behind the game interface, framed by a dark vignette.
- **Dynamic Light Dimming:** As `Light` decreases, the darkness overlay intensifies and creeps inward, reducing visibility of the island. At high Light, the brazier illuminates the surroundings clearly.
- **Day 6 Victory (Shroud Lifts):** Surviving Night 5 clears the dark shroud, brightening the island with a warm dawn palette.
- **Defeat / Game Over (Eyes in the Dark):** If `Light` reaches `0`, the screen drops to near-black, displaying an ominous **Game Over** banner with glowing red beast eyes peering from the dark—leaving only the **Reset Game** button active.

### Audio & Sound Design
- **Background Music:** Subtle, looping dark-fantasy island ambience (with a dedicated **Mute / Volume** toggle in the UI, respecting browser autoplay rules).
- **Action & Event SFX:** Short audio cues for stoking the brazier (fire crackle), foraging timber, harvesting Aether, upgrading runes, summoning wisps, night events (gale winds, shadow beast growl), and win/loss outcomes.

---

## 6. Four-Stage Engineering Roadmap
1. **Stage 1 — Python Core & CLI (`core_logic.py`, `game.py`, `pytest`):** Pure Python game engine, automated unit/regression tests, and a playable terminal loop.
2. **Stage 2 — Web Layer, UI & Audio (`Flask`, `HTML5`, `CSS3`, `JavaScript`):** Single-page web app with REST API endpoints, `game_over` state locking, dynamic island lighting, victory/defeat screens, and background music/SFX.
3. **Stage 3 — Persistence & Multi-User (`SQLite3`):** Migrate in-memory game state to SQLite for persistent saves and add a `users` table with session support so multiple players can play simultaneously.
4. **Stage 4 — Production Scaling & Deployment (`PostgreSQL` → `MySQL`):** Upgrade the database layer to PostgreSQL for live web deployment, with MySQL support as a multi-database stretch goal.