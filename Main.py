from urllib import response
import requests

def get_random_word():
    response = requests.get("https://random-word-api.herokuapp.com/word?number=1")
    if response.status_code == 200:
        return response.json()[0]
    else:
        print("error fetching word...")
        return "python"
    
def play_game():
    word = get_random_word()
    print(word)
    guessed_word = ['_'] * len(word)
    attempts = 10

    while attempts > 0:
        print('\nCurrent word: '+' '.join(guessed_word))
        
        guess = input("Guess a letter: ").lower()

        if guess in word:
            for i in range(len(word)):
                if word[i] == guess:
                    guessed_word[i] = guess
            print("YOU GOT IT!")
        else:
            attempts -= 1
            print("Wrong guess! Attempts left: "+ str(attempts))
        
        if '_' not in guessed_word:
            print('\nCongratulations!! You guessed the word: ' + word)
            break

    if attempts == 0 and '_' in guessed_word:
        print('\nYou\'ve run out of attempts! The word was: ' + word)


play_game()