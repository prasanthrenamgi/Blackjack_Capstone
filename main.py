import random
import os

LOGO = r"""
.------.            _     _            _    _
|A_  _ |.          | |   | |          | |  (_)
|( \/ ).-----.     | |__ | | __ _  ___| | __
| \  /|K /\  |     | '_ \| |/ _` |/ __| |/ /
|  \/ | /  \ |     | |_) | | (_| | (__|   <
`-----| \  / |     |_.__/|_|\__,_|\___|_|\_\
      |  \/ K|
      `------'
"""

CARDS = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]


def deal_card():
    """Returns a random card from the deck."""
    return random.choice(CARDS)


def calculate_score(cards):
    """Calculates the score and handles Aces."""
    if sum(cards) == 21 and len(cards) == 2:
        return 0

    score = sum(cards)

    while score > 21 and 11 in cards:
        cards.remove(11)
        cards.append(1)
        score = sum(cards)

    return score


def compare(user_score, computer_score):
    """Compares both scores and determines the winner."""

    if user_score == 0 and computer_score == 0:
        return "Draw! Both have Blackjack 🙃"
    elif user_score == 0:
        return "Blackjack! You win 😎"
    elif computer_score == 0:
        return "You lose! Opponent has Blackjack 😱"
    elif user_score > 21:
        return "You went over 21. You lose 😤"
    elif computer_score > 21:
        return "Opponent went over 21. You win 😁"
    elif user_score == computer_score:
        return "Draw 🙃"
    elif user_score > computer_score:
        return "You win 😃"
    else:
        return "You lose 😤"


def play_game():

    print(LOGO)

    user_cards = [deal_card(), deal_card()]
    computer_cards = [deal_card(), deal_card()]

    game_over = False

    while not game_over:

        user_score = calculate_score(user_cards)
        computer_score = calculate_score(computer_cards)

        print(f"\nYour cards: {user_cards}, current score: {user_score}")
        print(f"Computer's first card: {computer_cards[0]}")

        if user_score == 0 or computer_score == 0 or user_score > 21:
            game_over = True

        else:
            choice = input(
                "Type 'y' to draw another card or 'n' to stand: "
            ).lower()

            if choice == "y":
                user_cards.append(deal_card())
            elif choice == "n":
                game_over = True
            else:
                print("Invalid input. Enter 'y' or 'n'.")

    computer_score = calculate_score(computer_cards)

    while computer_score != 0 and computer_score < 17:
        computer_cards.append(deal_card())
        computer_score = calculate_score(computer_cards)

    user_score = calculate_score(user_cards)

    print("\n========== FINAL RESULTS ==========")
    print(f"Your final hand: {user_cards}, score: {user_score}")
    print(f"Computer's final hand: {computer_cards}, score: {computer_score}")

    print("\n" + compare(user_score, computer_score))
    print("===================================")


def main():

    while True:

        choice = input(
            "\nDo you want to play Blackjack? Type 'y' or 'n': "
        ).lower()

        if choice == "y":
            os.system("cls" if os.name == "nt" else "clear")
            play_game()

        elif choice == "n":
            print("\nThanks for playing Blackjack! 👋")
            break

        else:
            print("Invalid input. Enter 'y' or 'n'.")


if __name__ == "__main__":
    main()
