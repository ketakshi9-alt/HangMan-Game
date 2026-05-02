from flask import Flask, render_template, request, jsonify, session
from HangMan_Game import categories, choose_word, get_display, is_won

app = Flask(__name__)
app.secret_key = "your_secret_key_here"

@app.route("/")
def home():
    return render_template("index.html", categories=list(categories.keys()))

@app.route("/start", methods=["POST"])
def start():
    data = request.get_json()
    category = data.get("category")

    if category not in categories:
        return jsonify({"error": "Invalid category"}), 400

    word = choose_word(category)
    session["word"] = word
    session["guessed_letters"] = []
    session["chances"] = 10
    session["category"] = category

    return jsonify({
        "display": get_display(word, []),
        "chances": 10,
        "category": category
    })

@app.route("/guess", methods=["POST"])
def guess():
    if "word" not in session:
        return jsonify({"error": "Game not started"}), 400

    data = request.get_json()
    letter = data.get("guess", "").lower()

    if len(letter) != 1 or not letter.isalpha():
        return jsonify({"error": "Enter only one letter"}), 400

    word = session["word"]
    guessed_letters = session.get("guessed_letters", [])
    chances = session.get("chances", 10)

    if letter not in guessed_letters:
        guessed_letters.append(letter)

    if letter not in word:
        chances -= 1

    session["guessed_letters"] = guessed_letters
    session["chances"] = chances

    display = get_display(word, guessed_letters)

    if is_won(word, guessed_letters):
        return jsonify({"display": display, "chances": chances, "status": "win", "word": word})

    if chances == 0:
        return jsonify({"display": display, "chances": chances, "status": "lose", "word": word})

    return jsonify({"display": display, "chances": chances, "status": "playing"})

@app.route("/restart", methods=["POST"])
def restart():
    session.clear()
    return jsonify({"status": "restarted"})

if __name__ == "__main__":
    app.run(debug=True)