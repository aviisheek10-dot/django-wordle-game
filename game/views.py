import random
import os
from django.conf import settings  # Import settings to locate your project files safely
from django.shortcuts import render, redirect

def wordle_game(request):
    # 1. Initialize a clean game state if it doesn't exist yet
    if 'secret_word' not in request.session:
        # Define the exact path to words.txt in your main project directory
        words_file_path = os.path.join(settings.BASE_DIR, 'words.txt')
        
        try:
            with open(words_file_path, 'r') as f:
                # Read each line, strip spaces, and make sure it's an exact 5-letter word
                word_bank = [line.strip().upper() for line in f if len(line.strip()) == 5]
            
            # Safety backup: if your words.txt file happens to be completely empty
            if not word_bank:
                word_bank = ['APPLE']
                
        except FileNotFoundError:
            # Safety backup: if the file gets accidentally moved or deleted
            word_bank = ['SMILE', 'APPLE', 'BEACH', 'CLOUD', 'TIGER']

        request.session['secret_word'] = random.choice(word_bank)
        request.session['attempts_left'] = 6
        request.session['guesses'] = []  
        request.session['game_over'] = False
        request.session['message'] = "Welcome to Wordle Web! Enter a 5-letter word."

    secret_word = request.session['secret_word']

    # 2. Process incoming player guesses
    if request.method == 'POST':
        if 'reset' in request.POST:
            request.session.flush()
            return redirect('wordle_game')

        if not request.session['game_over']:
            guess = request.POST.get('word', '').strip().upper()

            if len(guess) != 5:
                request.session['message'] = "Oops! Your guess must be exactly 5 letters long."
            else:
                request.session['attempts_left'] -= 1
                
                feedback = []
                for i in range(5):
                    if guess[i] == secret_word[i]:
                        status = 'correct'  
                    elif guess[i] in secret_word:
                        status = 'present'  
                    else:
                        status = 'absent'   
                    feedback.append({'char': guess[i], 'status': status})
                
                past_guesses = request.session['guesses']
                past_guesses.append({'word': guess, 'feedback': feedback})
                request.session['guesses'] = past_guesses

                if guess == secret_word:
                    request.session['message'] = "Magnificent! You guessed the word correctly! 🎉"
                    request.session['game_over'] = True
                elif request.session['attempts_left'] <= 0:
                    request.session['message'] = f"Game Over! The secret word was: {secret_word}."
                    request.session['game_over'] = True
                else:
                    request.session['message'] = "Keep analyzing! Enter your next guess."

    context = {
        'message': request.session['message'],
        'guesses': request.session['guesses'],
        'game_over': request.session['game_over']
    }
    return render(request, 'game/index.html', context)