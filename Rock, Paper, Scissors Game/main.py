import random
from game_logic import determine_winner
from player import get_user_input
from computer import get_computer_choice



EMOJI_MAP = {
    "rock": "✊",
    "paper": "👋",
    "scissors": "✌️",
}

player_score = 0
computer_score = 0


valid_choices = ["rock", "paper", "scissors"]

play_again = "yes"


def get_emoji(choice):
    return EMOJI_MAP.get(choice)


def welcome_user():
    print("Welcome to Rock, Paper, Scissors!")

welcome_user()
# print("Welcome to Rock, Paper, Scissors!")

# valid_choices = ["rock", "paper", "scissors"]



# user_choice = get_user_input(valid_choices)

# print(f"You chose: {get_emoji(user_choice)}")


# computer_choice = get_computer_choice(valid_choices)


# print(f"Computer chose: {get_emoji(computer_choice)}")




result = ""

# result = determine_winner(user_choice, computer_choice)



while play_again == "yes":

    user_choice = get_user_input(valid_choices)

    print(f"You chose: {get_emoji(user_choice)}")

    computer_choice = get_computer_choice(valid_choices)

    print(f"Computer chose: {get_emoji(computer_choice)}")

    result = determine_winner(user_choice, computer_choice)

    print(result)

    if result == "You win!":
        player_score += 1
    elif result == "You lose!":
        computer_score += 1
    
    play_again = input("Do you want to play again? (yes/no): ")


print(f"Your score: {player_score}")
print(f"Computer score: {computer_score}")

print("Thank you for playing")



# while play_again == "yes":

#     user_choice = get_user_input(valid_choices)

#     print(f"You chose: {get_emoji(user_choice)}")

#     computer_choice = get_computer_choice(valid_choices)

#     print(f"Computer chose: {get_emoji(computer_choice)}")

#     result = determine_winner(user_choice, computer_choice)

#     print(result)
    
#     play_again = input("Do you want to play again? (yes/no): ")



# print(result)




# user_choice = input("Enter rock, paper, or scissors: ")
# user_choice = input("Enter rock, paper, or scissors: ").lower()




# def get_user_input(valid_choices):
#     user_choice = input("Enter rock, paper, or scissors: ").lower()

#     if user_choice not in valid_choices:
#         print("Oops! That's not a valid move. Please try again next time.")
#         exit()

#     return user_choice


# if user_choice not in valid_choices:
#     print("Oops! That's not a valid move. Please try again next time.")
#     exit()



# print(f"You chose: {user_choice}")



# def get_computer_choice(valid_choices):
#     computer_choice = random.choice(valid_choices)
#     return computer_choice


# computer_choice = random.choice(valid_choices)
# computer_choice = "rock"
# computer_choice = "paper"
# computer_choice = "scissors"

# print(f"Computer chose: {computer_choice}")

# result = ""

# def determine_winner(user_choice, computer_choice):

#     if user_choice == computer_choice:
#         result = "Draw!"
#     elif user_choice == "rock" and computer_choice == "scissors":
#         result = "You win!"
#     elif user_choice == "scissors" and computer_choice == "paper":
#         result = "You win!"
#     elif user_choice == "paper" and computer_choice == "rock":
#         result = "You win!"
#     else:
#         result = "You lose!"

#     return(result)

# result = determine_winner(user_choice, computer_choice)
# if user_choice == computer_choice:
#     result = "Draw!"
# elif user_choice == "rock" and computer_choice == "scissors":
#     result = "You win!"
# elif user_choice == "scissors" and computer_choice == "paper":
#     result = "You win!"
# elif user_choice == "paper" and computer_choice == "rock":
#     result = "You win!"
# else:
#     result = "You lose!"

# print(result)





















