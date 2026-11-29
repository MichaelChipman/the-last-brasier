""" Author: Michael Chipman
    Date: 2026-11-29
"""

from secrets import choice

from core_logic import Game

def main():
    game = Game()
    print("The Last Brazier -- Survive 5 Nights")
    while not game.is_game_over() and not game.is_victory():
        print(f"\nDay {game.day} - Light: {game.light} out of {game.max_light}, Aether: {game.aether}, Timber: {game.timber}, Wisps: {game.wisps}, Actions left: {game.actions_left}")
        print("Choose an action:")
        print("1. Forage Timber")
        print("2. Harvest Aether")
        print("3. Stoke Brazier")
        print("4. Upgrade Brazier")
        print("5. Summon Wisp")
        print("q. Quit")
        choice = input("Enter your choice: ").strip()

        if choice == '1':
            print(game.forage_timber())
        elif choice == '2':
            print(game.harvest_aether())
        elif choice == '3':
            print(game.stoke_brazier())
        elif choice == '4':
            print(game.upgrade_brazier())
        elif choice == '5':
            print(game.summon_wisp())
        elif choice == 'q':
            print("Thanks for playing!")
        else:
            print("Invalid choice. Enter 1-5 or 'q' to quit.")

        if game.actions_left == 0:
            print("No actions left for today. Advancing to the next day.")
            print(game.resolve_night())

        if game.is_victory():
            print(f"Congratulations! You've survived 5 nights with {game.light} light remaining and won the game!")
        elif game.is_game_over():
            print("Game Over! You've run out of light and lost the game.")
            exit()

if __name__ == "__main__":
    main()