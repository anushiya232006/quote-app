from flask import Flask
import random

app = Flask(__name__)

quotes = [
    "Believe in yourself 💪",
    "Never give up 🚀",
    "Success is coming 🔥",
    "You can do it 😎",
    "Stay strong 💯"
]

@app.route('/')
def home():
    return random.choice(quotes)

app.run(host="0.0.0.0", port=5000)