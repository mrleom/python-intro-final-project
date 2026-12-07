
# PokéBall | Sports IQ Academy

Real Pokémon data. Fictional soccer ratings. Strategic decisions.

PokéBall is an interactive Python application that transforms
Pokémon statistics into soccer athlete profiles, allowing users
to scout athletes, build a squad, and challenge their tactical
decision-making skills.

## API

This project uses the [PokeAPI](https://pokeapi.co/) REST API
to retrieve Pokémon attributes in real time.

The original statistics are reinterpreted as soccer attributes:

| Pokémon Statistic | Soccer Attribute |
|-------------------|------------------|
| HP | Stamina |
| Attack | Shooting |
| Defense | Tackling |
| Special Attack | Creativity |
| Special Defense | Positioning |
| Speed | Pace |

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

   # macOS/Linux
   source .venv/bin/activate

   # Windows (Git Bash)
   source .venv/Scripts/activate
   ```

3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

## Usage

```bash
python main.py
```

The application displays an interactive menu where users can
scout Pokémon, manage their recruited athletes, and participate
in a soccer position challenge.

An internet connection is required to retrieve Pokémon data.

## CLI Interactions

- **Scout athletes** — enter a Pokémon name to view its
  attributes, position ratings, and recommended playing
  positions. Choose whether to recruit the athlete.

- **View recruited athletes** — display your squad and
  each athlete's recommended position and rating.

- **Sports IQ challenge** — analyze an athlete's attributes,
  select a soccer position, and earn up to 10 points based
  on relative suitability.

- **5v5 Soccer Match** — coming soon.

- **Exit** — display the session summary and close the
  application.

Example Pokémon: `pikachu`, `charizard`, `blastoise`.

Available positions: `GK`, `DF`, `MF`, `FW`.

## Error Handling

The application handles invalid inputs, incorrect Pokémon
names, API errors, and network timeouts.

## Disclaimer

Soccer attributes, position ratings, and game points are
based on fictional game rules. Squad data and points are
stored during the current session.

---

Developed by Jason Mosquera
Code the Dream | Python Intro 26.4
