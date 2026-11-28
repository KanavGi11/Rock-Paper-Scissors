import random

CHOICES = {"1": "stone", "2": "paper", "3": "scissors"}

BEATS = {"stone": "scissors", "paper": "stone", "scissors": "paper"}


def get_user_choice():
    """Ask the player for a valid choice."""
    while True:
        print("\nChoose your move:")
        print("  1. Stone")
        print("  2. Paper")
        print("  3. Scissors")
        pick = input("Enter 1, 2 or 3: ").strip().lower()

        if pick in CHOICES:
            return CHOICES[pick]
        if pick in BEATS:  
            return pick
        print("Invalid input, please try again.")


def decide_winner(player, computer):
    """Return 'player', 'computer' or 'draw'."""
    if player == computer:
        return "draw"
    return "player" if BEATS[player] == computer else "computer"


def play_game():
    print("=" * 35)
    print("   STONE - PAPER - SCISSORS")
    print("=" * 35)

    player_score = 0
    computer_score = 0
    rounds = 0

    while True:
        player = get_user_choice()
        computer = random.choice(list(BEATS))
        rounds += 1

        print(f"\nYou chose:      {player.capitalize()}")
        print(f"Computer chose: {computer.capitalize()}")

        result = decide_winner(player, computer)
        if result == "player":
            player_score += 1
            print("You win this round!")
        elif result == "computer":
            computer_score += 1
            print("Computer wins this round!")
        else:
            print("It's a draw!")

        print(f"Score -> You: {player_score} | Computer: {computer_score}")

        again = input("\nPlay again? (y/n): ").strip().lower()
        if again != "y":
            break

    print("\n--- Final Result ---")
    print(f"Rounds played: {rounds}")
    print(f"You: {player_score} | Computer: {computer_score}")
    if player_score > computer_score:
        print("You won the game! 🎉")
    elif computer_score > player_score:
        print("Computer won the game. Better luck next time!")
    else:
        print("The game is a tie!")
    print("Thanks for playing!")


if __name__ == "__main__":
    play_game()
