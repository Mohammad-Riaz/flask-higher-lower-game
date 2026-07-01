from flask import Flask
from random import randint
from functools import wraps

app = Flask(__name__)


def center_content(function):
    @wraps(function)
    def wrapper(*args, **kwargs):
        html = function(*args, **kwargs)
        return (
            "<div style='text-align: center;'>"
            f"{html}"
            "</div>"
        )
    return wrapper


random_number = randint(0, 9)
print("The chosen number is: ",random_number)


@app.route("/")
@center_content
def home_page():
    return (
        "<h1>Guess a number between 0 and 9</h1>"
        "<img width='600' src='https://media3.giphy.com/media/v1.Y2lkPTc5MGI3NjExc2hmZGRwY2tlYjQ3ZnltZmllbGtmc25oeGI5MTVpbDdtcHRsZHN0cSZlcD12MV9pbnRlcm5hbF9naWZfYnlfaWQmY3Q9Zw/l378khQxt68syiWJy/giphy.gif'>"
    )


@app.route("/<int:guess_number>")
@center_content
def guess_page(guess_number):
    if guess_number < random_number:
        return (
            "<h1 style='color: purple;'>Too low, try again!</h1>"
            "<img width='600' src='https://media.giphy.com/media/v1.Y2lkPWVjZjA1ZTQ3aDd5NnAwbXA4a3o1Mm5vY3N3Ymh5am9pMnBtbzgzaDZ5OWk5aGtvbyZlcD12MV9naWZzX3NlYXJjaCZjdD1n/tUVVs8pPOACeI3zxfx/giphy.gif'>"
        )
    elif guess_number > random_number:
        return (
            "<h1 style='color: red;'>Too high, try again!</h1>"
            "<img width='600' src='https://media1.giphy.com/media/v1.Y2lkPTc5MGI3NjExMGdqOGd3OHA2ZmJ1MDl4ZGxramEwZng1c3I3dGs1MDIxanA3ZXRnOCZlcD12MV9pbnRlcm5hbF9naWZfYnlfaWQmY3Q9Zw/4Gqa8m5OnPWwC3OOj3/giphy.gif'>"
        )
    else:
        return (
            "<h1 style='color: green;'>You found me!</h1>"
            "<img width='900' src='https://media.giphy.com/media/v1.Y2lkPWVjZjA1ZTQ3Y3ZrN29kYWdzNnIwcW00cDFpN2tqc3puNWRqbHV6aHRxYXEzY3ltbSZlcD12MV9naWZzX3NlYXJjaCZjdD1n/MrT8iqXZUuy6P1ik9d/giphy.gif'>"
        )


if __name__ == "__main__":
    app.run(debug=True)