import random

food_list=["pizza","burger","pasta","maggie","soup"]
words = food_list
print("--------------")
print("HANGMAN GAME")
print("--------------")
print()
#1 choose random word
word = random.choice(words).lower()
#2 print dashes
dashes = ["_"] * len(word)
print("---------------------------------")
print(dashes)
print("---------------------------------")

guess = 0
def hangman(wrong_guess):
    match wrong_guess:
        #3 hangman drawings
        case 1:
            return """
                         °  

                        """
        case 2:
            return """
                                 °  
                                 |
                                """
        case 3:
            return """
                                 °  
                                /|
                                """
        case 4:
            return """
                                 °  
                                /|\\
                                """

        case 5:
            return """
                                 °  
                                /|\\
                                /"""
        case 6:
            return """
                                        °  
                                       /|\\
                                       / \\"""


wrong_guess = 0
while "_" in dashes and wrong_guess < 6:
    print()
    #4 guess a letter
    guess = input("Enter your guess:")
    #5 condition check
    for i in range(len(word)):
        if word[i] == guess:
            dashes[i] = guess
            print()
            print(f"CORRECT GUESS -> {guess}")
            print("-------------")
            print("**UPDATED**")
            print("-------------")
            print()
        if guess not in word:
            wrong_guess += 1
            if wrong_guess <= 6:
                print()
                print(f"WRONG GUESS -> {guess}")
                print("-----------------------")
                print("Hangman is coming...")
                print("-----------------------")
                print(hangman(wrong_guess))

                break
    print(dashes)
print()
# WIN OR LOSE
if wrong_guess <= 6 and "_" not in dashes:
    print("----------")
    print("YOU WIN!")
    print("----------")
else:
    print("----------")
    print("YOU LOSE!")
    print("----------")
    print(f"CORRECT WORD IS {word}")







