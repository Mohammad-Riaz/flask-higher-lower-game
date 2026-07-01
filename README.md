# Flask Higher Lower Game

A simple Flask web application where the user tries to guess a randomly generated number between **0** and **9** by entering the guess directly in the URL.

## Features

- Random number generated when the server starts.
- URL-based guessing (`/5`, `/8`, etc.).
- Color-coded feedback:
  - 🟣 Too Low
  - 🔴 Too High
  - 🟢 Correct
- GIF displayed for each outcome.
- Custom decorator used to center all page content.

## Technologies Used

- Python
- Flask
- HTML (returned from Flask routes)

## Installation

1. Clone the repository:

```bash
git clone https://github.com/Mohammad-Riaz/flask-higher-lower-game.git
```

2. Move into the project folder:

```bash
cd flask-higher-lower-game
```

3. Install Flask:

```bash
pip install flask
```

4. Run the application:

```bash
python main.py
```

5. Open your browser:

```
http://127.0.0.1:5000/
```

## How to Play

Visit the homepage and then enter a number in the URL.

Example:

```
http://127.0.0.1:5000/4
```

The page will tell you whether your guess is too high, too low, or correct.

## Project Structure

```
.
├── main.py
├── README.md
└── .gitignore
```