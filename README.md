
# PokéBall | Soccer Scout

Real Pokémon data. Fictional soccer athletes.

PokéBall is a Python CLI application that allows users to scout,
recruit, and compare Pokémon as fictional soccer athletes.

## API

This project uses the [PokeAPI](https://pokeapi.co/) API
to retrieve Pokémon statistics using the requests library.

| Pokémon Statistic | Soccer Attribute |
|-------------------|------------------|
| HP | Stamina |
| Attack | Shooting |
| Defense | Tackling |
| Special Attack | Creativity |
| Special Defense | Positioning |
| Speed | Pace |

Position ratings are calculated using weighted attributes.
The application recommends the highest-rated playing positions.

## Installation

1. Clone this repository:

   ```bash
   git clone https://github.com/mrleom/python-intro-final-project.git
   cd python-intro-final-project
   git checkout week-10-final-project
   ```

2. Create and activate a virtual environment:

   ```bash
   python -m venv .venv

   # Windows Git Bash
   source .venv/Scripts/activate

   # macOS/Linux
   source .venv/bin/activate
   ```

3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

## Usage

```bash
python main.py
```

The application displays an interactive menu. An internet
connection is required when scouting Pokémon.

## CLI Interactions

- **Scout a Pokemon** — enter a name to view attributes,
  position ratings, and optionally recruit the athlete.

- **View recruited athletes** — display your squad and
  recommended playing positions.

- **Compare two athletes** — automatically compare two
  recruits, or select two by name when more are available.

- **Exit** — close the application.

Example Pokémon: pikachu, charmander, blastoise.

The application handles invalid inputs, unknown Pokémon,
and common API errors.

## Disclaimer

Soccer attributes and ratings are fictional game rules,
not real measurements of athletic performance.

Recruited athletes are stored during the current session.

---

Developed by Jason Mosquera

Code the Dream | Python Intro 26.4
