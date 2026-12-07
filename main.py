
import requests

API_URL = "https://pokeapi.co/api/v2/pokemon/"

SPORTS = {
    "soccer": {
        "team_size": 5,
        "formation": ["GK", "DF", "DF", "MF", "FW"],
        "positions": {
            "GK": {
                "special-defense": 0.40,
                "defense": 0.30,
                "hp": 0.20,
                "speed": 0.10
            },
            "DF": {
                "defense": 0.35,
                "special-defense": 0.30,
                "hp": 0.15,
                "speed": 0.15,
                "attack": 0.05
            },
            "MF": {
                "special-attack": 0.30,
                "special-defense": 0.20,
                "hp": 0.15,
                "speed": 0.15,
                "attack": 0.10,
                "defense": 0.10
            },
            "FW": {
                "attack": 0.35,
                "speed": 0.20,
                "special-defense": 0.20,
                "special-attack": 0.15,
                "hp": 0.10
            }
        }
    }
}

ATTRIBUTE_NAMES = {
    "hp": "Stamina",
    "attack": "Shooting",
    "defense": "Tackling",
    "special-attack": "Creativity",
    "special-defense": "Positioning",
    "speed": "Pace"
}

POSITION_NAMES = {
    "GK": "Goalkeeper",
    "DF": "Defender",
    "MF": "Midfielder",
    "FW": "Forward"
}


# API INTEGRATION

def fetch_pokemon(name):
    """Fetch raw Pokemon data from PokeAPI."""
    try:
        response = requests.get(
            f"{API_URL}{name.lower().strip()}",
            timeout=10
        )

        response.raise_for_status()
        return response.json()

    except requests.exceptions.Timeout:
        print("\nRequest timed out. Please try again.")

    except requests.exceptions.HTTPError as error:
        if error.response.status_code == 404:
            print("\nPokemon not found. Check the spelling.")
        else:
            print(
                f"\nAPI request failed "
                f"(HTTP {error.response.status_code})."
            )

    except requests.exceptions.ConnectionError:
        print("\nUnable to connect. Check your internet connection.")

    except requests.exceptions.RequestException:
        print("\nUnable to retrieve Pokemon data.")

    return None


# DATA TRANSFORMATION

def process_pokemon(data):
    """Transform raw Pokemon data into an athlete profile."""
    athlete = {
        "id": data.get("id"),
        "name": data.get("name"),
        "height": data.get("height"),
        "weight": data.get("weight"),
        "types": [],
        "stats": {}
    }

    for item in data.get("types", []):
        athlete["types"].append(item["type"]["name"])

    for item in data.get("stats", []):
        stat_name = item["stat"]["name"]
        athlete["stats"][stat_name] = item["base_stat"]

    return athlete


# ATHLETE PROFILE

def display_athlete(athlete):
    """Display an athlete's original and soccer attributes."""
    print("\n" + "=" * 48)
    print(f"ATHLETE PROFILE | {athlete['name'].title()}")
    print("=" * 48)

    print(f"ID: {athlete['id']}")
    print(f"Type: {', '.join(athlete['types']).title()}")
    print(f"Height: {athlete['height'] / 10:.1f} m")
    print(f"Weight: {athlete['weight'] / 10:.1f} kg")

    print("\nATHLETE ATTRIBUTES")
    print("-" * 48)
    print(f"{'Pokemon Stat':18} {'Soccer Attribute':20} Value")
    print("-" * 48)

    for name, value in athlete["stats"].items():
        original = name.replace("-", " ").title()

        if name == "hp":
            original = "HP"

        label = ATTRIBUTE_NAMES.get(name, original)
        print(f"{original:18} {label:20} {value}")

    total = sum(athlete["stats"].values())

    print("-" * 48)
    print(f"Total attributes: {total}")


# SPORTS INTELLIGENCE ENGINE

def calculate_player_rating(athlete, sport, position):
    """Calculate a weighted position rating."""
    weights = SPORTS[sport]["positions"][position]
    rating = 0

    for stat, weight in weights.items():
        value = athlete["stats"].get(stat, 0)
        rating += value * weight

    return round(rating, 2)


def recommend_position(athlete, sport):
    """Identify the athlete's highest-rated positions."""
    ratings = {}

    for position in SPORTS[sport]["positions"]:
        ratings[position] = calculate_player_rating(
            athlete, sport, position
        )

    highest_rating = max(ratings.values())
    best_positions = []

    for position, rating in ratings.items():
        if rating == highest_rating:
            best_positions.append(position)

    return best_positions, highest_rating


def display_position_ratings(athlete, sport):
    """Display position ratings and recommendations."""
    print("\nPOSITION RATINGS")
    print("-" * 48)

    for position in SPORTS[sport]["positions"]:
        rating = calculate_player_rating(
            athlete, sport, position
        )

        print(f"{POSITION_NAMES[position]:15} {rating:.2f}")

    best_positions, highest_rating = recommend_position(
        athlete, sport
    )

    best_names = []

    for position in best_positions:
        best_names.append(POSITION_NAMES[position])

    print("-" * 48)
    print(f"Best position(s): {', '.join(best_names)}")
    print(f"Highest rating: {highest_rating:.2f}")


# RECRUITMENT

def recruit_athlete(athlete, athletes):
    """Recruit an athlete with user confirmation."""
    for recruited in athletes:
        if recruited["id"] == athlete["id"]:
            print("\nThis athlete is already in your squad.")
            return False

    while True:
        choice = input(
            f"\nRecruit {athlete['name'].title()}? (y/n): "
        ).strip().lower()

        if choice in ["y", "yes"]:
            athletes.append(athlete)
            print(f"\n{athlete['name'].title()} joined your squad!")
            return True

        elif choice in ["n", "no"]:
            print("\nAthlete not recruited.")
            return False

        else:
            print("Please enter y or n.")


# SPORTS IQ CHALLENGE

def scouting_challenge(athlete, sport):
    """Evaluate the user's position selection."""
    best_positions, highest_rating = recommend_position(
        athlete, sport
    )

    if highest_rating <= 0:
        print("\nInsufficient attribute data.")
        return 0

    display_athlete(athlete)

    print("\nSPORTS IQ CHALLENGE")
    print("-" * 48)
    print(f"Where should {athlete['name'].title()} play?")

    for position, name in POSITION_NAMES.items():
        print(f"{position} - {name}")

    while True:
        choice = input("\nChoose a position: ").strip().upper()

        if choice in SPORTS[sport]["positions"]:
            break

        print("Invalid position. Please try again.")

    chosen_rating = calculate_player_rating(
        athlete, sport, choice
    )

    suitability = (chosen_rating / highest_rating) * 100

    if choice in best_positions:
        feedback = "Optimal decision!"
        points = 10

    elif suitability >= 95:
        feedback = "Excellent alternative!"
        points = 8

    elif suitability >= 85:
        feedback = "Good tactical decision!"
        points = 5

    elif suitability >= 75:
        feedback = "Reasonable alternative."
        points = 2

    else:
        feedback = "Consider another position."
        points = 0

    best_names = []

    for position in best_positions:
        best_names.append(POSITION_NAMES[position])

    print("\nDECISION ANALYSIS")
    print("-" * 48)

    print(feedback)
    print(f"Selected position: {POSITION_NAMES[choice]}")
    print(f"Position rating: {chosen_rating:.2f}")
    print(f"Best position(s): {', '.join(best_names)}")
    print(f"Highest rating: {highest_rating:.2f}")
    print(f"Relative suitability: {suitability:.1f}%")
    print(f"Points earned: {points}/10")

    print(
        f"\nYour selection achieves {suitability:.1f}% "
        "of this athlete's best position rating."
    )

    return points


# MAIN APPLICATION

def main():
    athletes = []
    sport = "soccer"
    total_points = 0

    print("\nWelcome to Pokeball!")
    print("Real Pokemon data. Fictional soccer ratings.")

    while True:
        print("\n" + "=" * 48)
        print("          POKEBALL | SPORTS IQ ACADEMY")
        print("=" * 48)

        print(f"Sport: {sport.title()}")
        print(f"Athletes recruited: {len(athletes)}")
        print(f"Game points: {total_points}")

        print("\n1. Scout athletes")
        print("2. View recruited athletes")
        print("3. Sports IQ challenge")
        print("4. 5v5 Soccer Match (Coming soon)")
        print("5. Exit")

        choice = input("\nChoose an option: ").strip()

        if choice == "1":
            name = input("Enter Pokemon name: ").strip().lower()

            if not name:
                print("Please enter a Pokemon name.")
                continue

            data = fetch_pokemon(name)

            if data is not None:
                athlete = process_pokemon(data)
                display_athlete(athlete)
                display_position_ratings(athlete, sport)
                recruit_athlete(athlete, athletes)

        elif choice == "2":
            if not athletes:
                print("\nYour squad is empty.")

            else:
                print("\nYOUR SQUAD")
                print("-" * 48)

                print(f"{'Athlete':16} {'Position':15} Rating")
                print("-" * 48)

                for athlete in athletes:
                    positions, rating = recommend_position(
                        athlete, sport
                    )

                    name = athlete["name"].title()
                    roles = "/".join(positions)

                    print(f"{name:16} {roles:15} {rating:.2f}")

                print("-" * 48)
                print(f"Total athletes: {len(athletes)}")

        elif choice == "3":
            name = input("Enter Pokemon name: ").strip().lower()

            if not name:
                print("Please enter a Pokemon name.")
                continue

            data = fetch_pokemon(name)

            if data is not None:
                athlete = process_pokemon(data)
                total_points += scouting_challenge(athlete, sport)

        elif choice == "4":
            print("\n5V5 SOCCER MATCH")
            print("-" * 48)
            print("Coming soon!")

        elif choice == "5":
            print("\nSESSION SUMMARY")
            print("-" * 48)
            print(f"Athletes recruited: {len(athletes)}")
            print(f"Game points: {total_points}")
            print("\nThanks for playing Pokeball!")
            break

        else:
            print("\nInvalid option. Choose 1-5.")


if __name__ == "__main__":
    main()
