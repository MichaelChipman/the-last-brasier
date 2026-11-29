# The Last Brazier

**Author:** Michael Chipman  
**Date:** November 28, 2026  

A single-player, 5-night magic survival mini-game built to practice full-stack software engineering—progressing from a pure Python CLI engine to a Flask + SQLite web application.

## How to Play
You are stranded on a dark island with a single Mana Brazier. Each day, you have **3 actions** to forage timber, harvest Aether, stoke or upgrade your brazier, and summon helper Wisps. Survive 5 escalating nights without letting your Light reach zero.

For full game rules, math, and the 3-stage roadmap, see [DESIGN.md](DESIGN.md).

## Tech Stack
- **Core Engine & Testing:** Python 3, `pytest`
- **Backend API:** Flask
- **Database:** SQLite3
- **Frontend:** HTML5, CSS3, JavaScript

## Getting Started
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1