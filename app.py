from flask import Flask, g, jsonify, request
from core_logic import Game

app = Flask(__name__)

game = Game()

def build_state(message=""):

    return {"day": game.day,"light": game.light,
            "timber": game.timber,"aether": game.aether,
            "brazier_level": game.brazier_level,
            "wisps": game.wisps, "actions_left": game.actions_left, 
            "game_over": game.is_game_over(), "victory": game.is_victory(),
            "game_ended": game.is_ended(),
            "message": message
            }

@app.get("/")
def index():
    return app.send_static_file("index.html")

@app.get("/api/state")
def get_state():
    return build_state()

@app.post("/api/reset")
def reset_game():
    global game 
    game = Game()
    return build_state("New game started.")

@app.post("/api/forage")
def forage_timber():
    result = game.forage_timber()
    return build_state(result)

@app.post("/api/harvest")
def harvest_aether():
    result = game.harvest_aether()
    return build_state(result)

@app.post("/api/stoke_brazier")
def stoke_brazier():
    result = game.stoke_brazier()
    return build_state(result)

@app.post("/api/upgrade_brazier")
def upgrade_brazier():
    result = game.upgrade_brazier()
    return build_state(result)

@app.post("/api/summon_wisp")
def summon_wisp():
    result = game.summon_wisp()
    return build_state(result)

@app.post("/api/resolve_night")
def resolve_night():
    result = game.resolve_night()
    return build_state(result)

if __name__ == "__main__":
    app.run(debug=True)