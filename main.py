
import requests

API_URL = "https://pokeapi.co/api/v2/pokemon/"

# Pokemon statistics interpreted as soccer attributes.
ATTRIBUTE_NAMES = {
    "hp": "Stamina",
    "attack": "Shooting",
    "defense": "Tackling",
    "special-attack": "Creativity",
    "special-defense": "Positioning",
    "speed": "Pace"
}

# Attribute weights for each soccer position.
POSITION_WEIGHTS = {
    "Goalkeeper": {
        "special-defense": 0.40,
        "defense": 0.30,
        "hp": 0.20,
        "speed": 0.10
    },
    "Defender": {
        "defense": 0.35,
        "special-defense": 0.30,
        "hp": 0.15,
        "speed": 0.15,
        "attack": 0.05
    },
    "Midfielder": {
        "special-attack": 0.30,
        "special-defense": 0.20,
        "hp": 0.15,
        "speed": 0.15,
        "attack": 0.10,
        "defense": 0.10
    },
    "Forward": {
        "attack": 0.35,
        "speed": 0.20,
        "special-defense": 0.20,
        "special-attack": 0.15,
        "hp": 0.10
    }
}


def fetch_pokemon(name):
    """Retrieve Pokemon data from PokeAPI."""
    try:
        response = requests.get(API_URL + name, timeout=10)

        if response.status_code == 404:
            print("Pokemon not found. Check the spelling.")
            return None

        response.raise_for_status()
        return response.json()

    except requests.exceptions.Timeout:
        print("Request timed out. Please try again.")

    except requests.exceptions.RequestException:
        print("Unable to retrieve Pokemon data.")

    return None


def process_pokemon(data):
    """Extract the Pokemon's name and statistics."""
    try:
        athlete = {
            "name": data["name"],
            "stats": {}
        }

        for item in data["stats"]:
            stat = item["stat"]["name"]
            athlete["stats"][stat] = item["base_stat"]

        for stat in ATTRIBUTE_NAMES:
            if stat not in athlete["stats"]:
                print("Missing athlete statistics.")
                return None

            if not isinstance(athlete["stats"][stat], int):
                print("Invalid athlete statistics.")
                return None

        return athlete

    except (KeyError, TypeError):
        print("Incomplete Pokemon data.")
        return None


def calculate_position_ratings(athlete):
    """Calculate a weighted rating for each position."""
    ratings = {}

    for position, weights in POSITION_WEIGHTS.items():
        rating = 0

        for stat, weight in weights.items():
            rating += athlete["stats"][stat] * weight

        ratings[position] = round(rating, 2)

    return ratings


def recommend_positions(ratings):
    """Find the highest-rated positions."""
    highest = max(ratings.values())
    best_positions = []

    for position, rating in ratings.items():
        if rating == highest:
            best_positions.append(position)

    return best_positions


def display_athlete(athlete):
    """Display athlete attributes and position ratings."""
    print("\n" + "=" * 40)
    print(f"ATHLETE PROFILE | {athlete['name'].title()}")
    print("=" * 40)

    print("\nSoccer attributes")
    print("-" * 40)

    for stat, attribute in ATTRIBUTE_NAMES.items():
        print(f"{attribute:15} {athlete['stats'][stat]}")

    ratings = calculate_position_ratings(athlete)

    print("\nPosition ratings")
    print("-" * 40)

    for position, rating in ratings.items():
        print(f"{position:15} {rating:.2f}")

    print(f"\nRecommended: {', '.join(recommend_positions(ratings))}")


def scout_pokemon(athletes):
    """Scout and optionally recruit a Pokemon."""
    name = input("Enter Pokemon name: ").strip().lower()

    if not name or not name.replace("-", "").isalpha():
        print("Please enter a valid Pokemon name.")
        return

    data = fetch_pokemon(name)

    if data is None:
        return

    athlete = process_pokemon(data)

    if athlete is None:
        return

    display_athlete(athlete)

    for recruited in athletes:
        if recruited["name"] == athlete["name"]:
            print("\nThis athlete is already recruited.")
            return

    while True:
        choice = input("\nRecruit this athlete? (y/n): ").strip().lower()

        if choice == "y":
            athletes.append(athlete)
            print(f"{athlete['name'].title()} recruited!")
            break

        elif choice == "n":
            print("Athlete not recruited.")
            break

        else:
            print("Please enter y or n.")


def view_athletes(athletes):
    """Display the recruited athletes."""
    if not athletes:
        print("\nNo athletes recruited yet.")
        return

    print("\nYOUR SQUAD")
    print("-" * 40)

    for athlete in athletes:
        ratings = calculate_position_ratings(athlete)
        positions = recommend_positions(ratings)

        print(
            f"{athlete['name'].title()} | "
            f"{', '.join(positions)} | "
            f"{max(ratings.values()):.2f}"
        )


def compare_athletes(athletes):
    """Compare two recruited athletes."""
    if len(athletes) < 2:
        print("\nRecruit at least two athletes first.")
        return

    if len(athletes) == 2:
        first = athletes[0]
        second = athletes[1]

    else:
        view_athletes(athletes)

        first_name = input("First athlete name: ").strip().lower()
        second_name = input("Second athlete name: ").strip().lower()

        first = None
        second = None

        for athlete in athletes:
            if athlete["name"] == first_name:
                first = athlete

            if athlete["name"] == second_name:
                second = athlete

        if first is None or second is None:
            print("Athlete not found in your squad.")
            return

        if first_name == second_name:
            print("Choose two different athletes.")
            return

    print("\nATHLETE COMPARISON")
    print("-" * 55)

    print(
        f"{'Attribute':15} "
        f"{first['name'].title():>18} "
        f"{second['name'].title():>18}"
    )

    for stat, attribute in ATTRIBUTE_NAMES.items():
        print(
            f"{attribute:15} "
            f"{first['stats'][stat]:>18} "
            f"{second['stats'][stat]:>18}"
        )

    first_ratings = calculate_position_ratings(first)
    second_ratings = calculate_position_ratings(second)

    print("\nPOSITION RATINGS")
    print("-" * 55)

    for position in POSITION_WEIGHTS:
        print(
            f"{position:15} "
            f"{first_ratings[position]:>18.2f} "
            f"{second_ratings[position]:>18.2f}"
        )

    print("\nRECOMMENDED POSITIONS")
    print("-" * 55)

    print(
        f"{first['name'].title()}: "
        f"{', '.join(recommend_positions(first_ratings))}"
    )

    print(
        f"{second['name'].title()}: "
        f"{', '.join(recommend_positions(second_ratings))}"
    )


def main():
    athletes = []

    while True:
        print("\n" + "=" * 40)
        print("       POKEBALL | SOCCER SCOUT")
        print("=" * 40)
        print(f"Athletes recruited: {len(athletes)}")

        print("\n1. Scout a Pokemon")
        print("2. View recruited athletes")
        print("3. Compare two athletes")
        print("4. Exit")

        choice = input("\nChoose an option: ").strip()

        if choice == "1":
            scout_pokemon(athletes)

        elif choice == "2":
            view_athletes(athletes)

        elif choice == "3":
            compare_athletes(athletes)

        elif choice == "4":
            print("\nThanks for using Pokeball!")
            break

        else:
            print("Invalid option. Choose 1-4.")


if __name__ == "__main__":
    main()
