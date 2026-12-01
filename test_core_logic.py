"""
Author: Michael Chipman
Date: 2026-11-29
"""
import pytest
from core_logic import Game


def test_game_initial_state():
    g = Game()
    assert g.day == 1
    assert g.light == 50
    assert g.timber == 2
    assert g.aether == 1
    assert g.brazier_level == 1
    assert g.wisps == 0
    assert g.actions_left == 3
    assert not g.is_game_over()
    assert not g.is_victory()

def test_day_actions_and_light_cap():
    g = Game()
    g.timber = 2
    g.aether = 1
    g.light = 50
    g.actions_left = 3

    g.forage_timber()
    assert g.timber == 4
    assert g.actions_left == 2

    g.harvest_aether()
    assert g.aether == 2
    assert g.actions_left == 1

    g.stoke_brazier()
    assert g.light == 75
    assert g.actions_left == 0

    g2 = Game()
    g2.light = 90

    g2.stoke_brazier()
    assert g2.light == 100  # Light should not exceed max_light

def test_guard_clauses_do_not_spend_actions():
    g = Game()
    g.aether = 1
    g.timber = 2
    g.brazier_level = 1
    g.actions_left = 3

    g.upgrade_brazier()
    assert g.brazier_level == 1
    assert g.timber == 2
    assert g.actions_left == 3

    g.actions_left = 0
    g.forage_timber()
    assert g.timber == 2
    assert g.actions_left == 0

def test_resolve_night_calm(monkeypatch: pytest.MonkeyPatch):
    monkeypatch.setattr("core_logic.random.choices", lambda *args, **kwargs: ["Calm Night"])

    g = Game()
    g.resolve_night()

    assert g.day == 2
    assert g.light == 30  # 50 - (20 + 0)
    assert g.actions_left == 3


def test_resolve_night_clear_sky(monkeypatch: pytest.MonkeyPatch):
    monkeypatch.setattr("core_logic.random.choices", lambda *args, **kwargs: ["Clear Sky"])

    g = Game()
    g.resolve_night()

    assert g.day == 2
    assert g.light == 35  # 50 - (20 - 5)
    assert g.actions_left == 3


def test_resolve_night_howling_gale(monkeypatch: pytest.MonkeyPatch):
    monkeypatch.setattr("core_logic.random.choices", lambda *args, **kwargs: ["Howling Gale"])

    g = Game()
    g.resolve_night()

    assert g.day == 2
    assert g.light == 20  # 50 - (20 + 10)
    assert g.actions_left == 3


def test_resolve_night_shadow_beast(monkeypatch: pytest.MonkeyPatch):
    monkeypatch.setattr("core_logic.random.choices", lambda *args, **kwargs: ["Shadow Beast"])

    # Brazier Level 1: base 20 - protection 0 + modifier 15 = 35 drain
    g1 = Game()
    g1.resolve_night()
    assert g1.light == 15

    # Brazier Level 2: base 20 - protection 5 + modifier 5 = 20 drain
    g2 = Game()
    g2.brazier_level = 2
    g2.resolve_night()
    assert g2.light == 30

def test_summon_wisp_and_max_cap():
    g = Game()
    g.aether = 4
    g.actions_left = 3

    # Summon 1 wisp: costs 2 Aether and 1 action
    g.summon_wisp()
    assert g.wisps == 1
    assert g.aether == 2
    assert g.actions_left == 2

    # Guard clause: cannot exceed max 3 wisps
    g.wisps = 3
    g.aether = 4
    g.actions_left = 2

    g.summon_wisp()
    assert g.wisps == 3
    assert g.aether == 4
    assert g.actions_left == 2


def test_wisps_auto_gather_on_new_day(monkeypatch: pytest.MonkeyPatch):
    monkeypatch.setattr("core_logic.random.choices", lambda *args, **kwargs: ["Calm Night"])

    g = Game()
    g.wisps = 2
    starting_timber = g.timber
    starting_aether = g.aether

    g.resolve_night()

    assert g.day == 2
    assert g.timber == starting_timber + 2
    assert g.aether == starting_aether + 2

def test_upgrade_brazier_and_stoke_scaling():
    g = Game()
    g.timber = 4
    g.aether = 2
    g.light = 50
    g.actions_left = 3

    # Upgrade to Level 2: costs 2 Timber, 2 Aether, 1 action
    g.upgrade_brazier()
    assert g.brazier_level == 2
    assert g.timber == 2
    assert g.aether == 0
    assert g.actions_left == 2

    # Stoke at Level 2: +25 base + 5 bonus = +30 Light
    g.stoke_brazier()
    assert g.light == 80
    assert g.timber == 0
    assert g.actions_left == 1


def test_game_over_when_light_hits_zero(monkeypatch: pytest.MonkeyPatch):
    monkeypatch.setattr("core_logic.random.choices", lambda *args, **kwargs: ["Calm Night"])

    g = Game()
    g.light = 10  # Day 1 Calm Night drains 20 -> hits 0

    result = g.resolve_night()

    assert g.light == 0
    assert g.is_game_over()
    assert g.day == 1  # Day should not advance on game over
    assert "Game Over" in result


def test_victory_on_final_night(monkeypatch: pytest.MonkeyPatch):
    monkeypatch.setattr("core_logic.random.choices", lambda *args, **kwargs: ["Calm Night"])

    g = Game()
    g.day = 5  # Adjust to your final playable day if is_victory() checks a different number
    g.light = 100

    result = g.resolve_night()

    assert not g.is_game_over()
    assert g.is_victory()
    assert "survived the final night" in result

def test_actions_and_night_blocked_after_defeat(monkeypatch: pytest.MonkeyPatch):
    monkeypatch.setattr("core_logic.random.choices", lambda *args, **kwargs: ["Calm Night"])

    g = Game()
    g.light = 0  # Defeat state
    g.timber = 10
    g.aether = 10
    g.actions_left = 3
    g.brazier_level = 1
    g.wisps = 0
    starting_day = g.day

    assert g.is_game_over()

    # Try every day action
    g.forage_timber()
    g.harvest_aether()
    g.stoke_brazier()
    g.upgrade_brazier()
    g.summon_wisp()

    assert g.timber == 10
    assert g.aether == 10
    assert g.light == 0
    assert g.brazier_level == 1
    assert g.wisps == 0
    assert g.actions_left == 3

    # Try resolving night again
    g.resolve_night()
    assert g.day == starting_day
    assert g.light == 0
    assert g.actions_left == 3


def test_actions_and_night_blocked_after_victory(monkeypatch: pytest.MonkeyPatch):
    monkeypatch.setattr("core_logic.random.choices", lambda *args, **kwargs: ["Calm Night"])

    g = Game()
    g.day = 7
    g.light = 100
    g.resolve_night()  # Trigger victory state

    assert g.is_victory()

    # Give plenty of resources and actions to ensure the lock—not resource guards—blocks them
    g.timber = 10
    g.aether = 10
    g.actions_left = 3
    g.brazier_level = 1
    g.wisps = 1
    victory_day = g.day
    victory_light = g.light

    # Try every day action
    g.forage_timber()
    g.harvest_aether()
    g.stoke_brazier()
    g.upgrade_brazier()
    g.summon_wisp()

    assert g.timber == 10
    assert g.aether == 10
    assert g.light == victory_light
    assert g.brazier_level == 1
    assert g.wisps == 1
    assert g.actions_left == 3

    # Try resolving night again
    g.resolve_night()
    assert g.day == victory_day
    assert g.light == victory_light
    assert g.timber == 10
    assert g.aether == 10