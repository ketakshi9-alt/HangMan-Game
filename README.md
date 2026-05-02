# Hangman Game

A stylish **Hangman web game** built with **Python Flask**, HTML, CSS, and JavaScript.  
The player selects a category, guesses one letter at a time, and gets 10 chances to reveal the hidden word.

## Features

- Choose from 5 categories.
- Guess one letter at a time.
- Correct letters appear in the right position.
- 10 chances before the game ends.
- Attractive 2D-style game UI.
- Restart the game anytime.

## Technologies Used

- Python
- Flask
- HTML
- CSS
- JavaScript

## Project Structure

```bash
HangMan Game/
├── app.py
├── hangman_game.py
├── templates/
│   └── index.html
├── static/
│   └── style.css
└── README.md
```

## How It Works

1. Select a category.
2. Click **Start Game**.
3. Guess one letter at a time.
4. Correct letters are shown in the word.
5. Wrong guesses reduce chances.
6. If you reveal the full word, you win.
7. If chances reach zero, you lose.

## Categories

- Animals
- Countries
- Fruits
- Movies
- Programming

## Setup Instructions

### 1. Clone the repository

```bash
git clone https://github.com/your-username/hangman-game.git
cd hangman-game
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment

#### Windows
```bash
venv\Scripts\activate
```

#### macOS/Linux
```bash
source venv/bin/activate
```

### 4. Install Flask

```bash
pip install flask
```

### 5. Run the application

```bash
python app.py
```

### 6. Open in browser

Go to:

```bash
http://127.0.0.1:5000/
```

## Game Rules

- You can guess only one letter at a time.
- Correct letters are revealed in their exact positions.
- Wrong guesses decrease your chances by 1.
- The game starts with 10 chances.

## Future Improvements

- Add sound effects.
- Add animations for the hangman drawing.
- Add a scoreboard.
- Add difficulty levels.
- Add word hint system.

## Author

Ketakshi Koshti
