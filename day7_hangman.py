import random
import hangman_words
import hangman_logo
import hangman_stage

lives= 6

print(hangman_logo.logo)
print ("you only have 6 life, every time you guess wrong letter you will loss a life")
#computer chooses a word
chosen_word = random.choice(hangman_words.word_list)
print (chosen_word)

#no. of blank for the given word
placeholder=""
word_length = len(chosen_word)
for position in range(word_length):
    placeholder +="_"
print (placeholder)

#gusse the letters
game_over = False
list_=[]
while not game_over:

    guess = input("Guess a word: ").lower()
    if guess in list_:
        print (f"You already guessed this word {guess}")
#display chosen letter if correct
    display = ""
    for letter in chosen_word:
        if letter == guess:
            display+=letter
            list_.append(guess)
        elif letter in list_:
            display+=letter


        else:
            display+="_"


    print(display)

    if guess not in chosen_word:
        lives-=1
        print (f"you have {lives} lives left out of 6")
        if lives == 0:
            game_over = True
            print("You lost!")

    if "_" not in display:
        game_over = True
        print("You win!")

    print(hangman_stage.stages[lives])