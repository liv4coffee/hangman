import json
import random

# loading files:
with open("word_list.json") as file:
    word_list = json.load(file)

with open("names_list.json") as file:
    names_list = json.load(file)

with open("pictogramme.txt") as file:
    drawings = file.read().split("<END>")

with open("translations.json") as file:
    translations = json.load(file)

# dictionaries
difficulties = {"en": {'easy': 10, 'medium': 8, 'hard': 6},
                "de": {'einfach': 10, 'mittel': 8, 'schwer': 6}}

languages = {'english': 'en', 'german' : 'de'}

# start settings
language = "en"
text = translations[language]
games_finished = 0
win_score = 0

# functions:
def start_menu(current_language):
    while True:
        response = input(text["menu"].format(languages=list(languages))).lower().strip()
        if response == "":
            return current_language
        elif response in languages:
            return languages[response]
        else:
            continue

def choose_lives():
    while True:
        difficulty = input(text["pick_difficulty"]).lower()
        if difficulty in difficulties[language]:
            return difficulties[language][difficulty]

def check_input_type(inp):
    return inp.isalpha()

class HangmanGame:
    def __init__(self, word, name, lives, text_translation, drawings_imp):
        self.word = word
        self.name = name
        self.lives = lives
        self.text = text_translation
        self.drawings = drawings_imp
        self.word_feedback = ["_"]*len(self.word)
        self.false_guesses = []

    def get_guess(self):
        return input(self.text["guess_letter"]).lower()

    def reveal_word(self, inp_letter):
        for index, letter in enumerate(self.word):
            if letter == inp_letter:
                self.word_feedback[index] = inp_letter

    def give_feedback(self):
        display_text = self.text["word"] + self.list_to_word(True)
        if len(self.false_guesses) > 0:
            display_text += self.text["not_included"] + ', '.join(self.false_guesses)
        drawing = self.drawings[10 - self.lives].strip('\n').splitlines()
        drawing_width = max([len(line) for line in drawing])
        indent = (len(display_text) - drawing_width) // 2
        drawing = "\n".join(' ' * indent + line for line in drawing)
        print(f"{display_text}\n"
              f"\n{drawing}"
              f"\n{' ' * (indent + 1) + self.name}\n")

    def list_to_word(self, with_space):
        if with_space:
            return " ".join(self.word_feedback)
        else:
            return "".join(self.word_feedback)

    def player_input(self):
        while True:
            user_input = self.get_guess()
            if not check_input_type(user_input):
                print(self.text["input_warning"])
                continue
            elif user_input in self.false_guesses or user_input in self.word_feedback:
                print(self.text["repetition_warning"])
                continue
            else:
                return user_input

    def game_round(self):
        while self.lives > 0:
            guess = self.player_input()

            # if it's a letter:
            if len(guess) == 1:
                if guess in self.word:
                    self.reveal_word(guess)
                else:
                    self.false_guesses.append(guess)
                    self.lives -= 1

                if self.list_to_word(False) == self.word:
                    break
                else:
                    self.give_feedback()
            # if it's a word:
            else:
                if guess == self.word:
                    break
                else:
                    self.lives -= 1
                    self.false_guesses.append(guess)
                    print(self.text["not_the_word"].format(guess=guess))
                    self.give_feedback()

    def check_result(self):
        if self.lives > 0:
            print(self.text["you_won"].format(word=self.word.upper(), name=self.name))
            return 1
        else:
            print(self.text["you_lost"].format(word=self.word, name=self.name))
            return 0

    def play_game(self):
        print(
            self.text["welcome"].format(
                lives=self.lives,
                name=self.name,
                word=self.list_to_word(True)
            )
        )

        self.game_round()

        return self.check_result()



# game loop
while True:
    language = start_menu(language)
    text = translations[language]

    word_options = word_list[language]

    game = HangmanGame(
        word = random.choice(word_options).lower(),
        name = random.choice(names_list),
        lives = choose_lives(),
        text_translation = translations[language],
        drawings_imp = drawings
    )

    win_score += game.play_game()

    games_finished += 1

    print(f"{text["score"]} {win_score}/{games_finished}")
