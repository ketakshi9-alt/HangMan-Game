import random

categories = {
    "Animals": ["python", "tiger", "elephant", "giraffe", "monkey"],
    "Countries": ["india", "canada", "brazil", "japan", "france"],
    "Fruits": ["apple", "banana", "mango", "orange", "grapes"],
    "Movies": ["avatar", "inception", "titanic", "joker", "dune"],
    "Programming": ["python", "flask", "django", "javascript", "mongodb"]
}

def choose_word(category):
    return random.choice(categories[category])

def get_display(word, guessed_letters):
    return " ".join(letter if letter in guessed_letters else "_" for letter in word)

def is_won(word, guessed_letters):
    return all(letter in guessed_letters for letter in word)