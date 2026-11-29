# Game Design Document — The Last Brazier

**Author:** Michael Chipman  
**Date:** November 28, 2026  

---

## 1. Core Concept & Win/Loss Conditions
You are stranded on a shrouded island with a single **Mana Brazier**. Survive **5 Nights** until rescue arrives.

- **Win Condition:** Survive the end of Night 5 with `Light > 0`.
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

---

## 3. Day Phase (Choose 3 Actions)
Each action consumes **1 Action Point**. When `Actions == 0`, the Night Phase begins automatically.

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

## 5. Three-Stage Engineering Roadmap
1. **Stage 1 — Python Core & CLI (`core_logic.py`, `game.py`, `pytest`):** Pure Python game engine, unit tests, and a playable terminal loop.
2. **Stage 2 — Web Layer (`Flask`, `HTML5`, `CSS3`, `JavaScript`):** Single-page web app with a glowing Light meter, Day/Night theme shift, and clickable action buttons.
3. **Stage 3 — Persistence (`SQLite3`):** Save completed runs (Win/Loss, Nights Survived, Final Light) to display a "Hall of Survivors" scoreboard.