# The Last Brazier

**Author:** Michael Chipman  
**Started:** November 28, 2026  

A lightweight, server-authoritative 5-night magic survival web game built with a Python/Flask REST API and vanilla HTML, CSS, and JavaScript. Designed with clean separation of concerns, automated `pytest` coverage, and a progressive architecture scaling from a pure Python engine to a multi-user database-backed web application.

<!-- Screenshot will go here once UI styling is complete -->

## How to Play
You are stranded on a dark island with a single Mana Brazier. Each day, you have **3 actions** to harvest Timber, gather Aether, stoke or upgrade your brazier, and summon helper Wisps. Survive 5 escalating nights without letting your Light reach zero.

For full game rules, math, and architecture specs, see [DESIGN.md](DESIGN.md).

## Tech Stack
- **Core Engine & Testing:** Python 3, `pytest`
- **Backend API:** Flask (REST API)
- **Frontend:** Vanilla HTML5, CSS3, JavaScript (`fetch` API)
- **Database (Planned):** SQLite3 → PostgreSQL → MySQL

## Project Structure
```text
├── app.py               # Flask server and REST API endpoints
├── core_logic.py        # Pure Python game state, rules, and turn resolution
├── game.py              # Original CLI version of the game
├── test_core_logic.py   # Automated pytest suite for game rules and edge cases
├── static/              # Frontend UI (index.html, app.js, style.css, assets)
├── DESIGN.md            # Game mechanics, data schema, and architecture blueprint
├── LICENSE              # MIT License
└── README.md            # Project overview, setup, and roadmap
```

## Getting Started

### 1. Set Up the Environment (Windows PowerShell)
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install flask pytest
```

### 2. Run the Web App
```powershell
python app.py
```
Open your browser and go to **`http://127.0.0.1:5000/`**.

### 3. Run the Automated Tests
```powershell
pytest
```

## Roadmap
- [x] Core turn-based CLI game engine (`core_logic.py`, `game.py`)
- [x] Automated `pytest` suite for core rules and edge cases (`test_core_logic.py`)
- [x] Flask REST API & playable HTML/JS frontend
- [x] Log post-game action bug in GitHub Issues
- [x] Add regression tests to `pytest` suite
- [x] Fix post-game action lock (`game_over` flag & UI button disable)
- [ ] Style UI to match `DESIGN.md` dark-fantasy theme
- [ ] Migrate game state to SQLite for persistent saves
- [ ] Add `users` table & session support for multi-user play
- [ ] Upgrade database layer to PostgreSQL for production deployment
- [ ] Add MySQL support as a multi-database stretch goal
- [ ] Deploy live web demo

## License
This project is licensed under the MIT License — see the [LICENSE](LICENSE) file for details.