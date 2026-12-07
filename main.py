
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
                "defense": 0.45,
                "speed": 0.20,
                "hp": 0.15,
                "special-defense": 0.15,
                "attack": 0.05
            },
            "MF": {
                "special-attack": 0.35,
                "speed": 0.25,
                "hp": 0.15,
                "attack": 0.10,
                "defense": 0.10,
                "special-defense": 0.05
            },
            "FW": {
                "attack": 0.45,
                "speed": 0.30,
                "special-attack": 0.15,
                "hp": 0.10
            }
        }
    }
}


def fetch_pokemon(name):
    """Fetch raw Pokemon data from PokeAPI."""
    try:
        response = requests.get(
            f"{API_URL}{name.lower().strip()}",
            timeout=10
        )
        response.raise_for_status()
        return response.json()

    except requests.exceptions.RequestException as error:
        print(f"Error fetching Pokemon: {error}")
        return None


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


def display_athlete(athlete):
    """Display an athlete's scouting report."""
    print("\n" + "=" * 35)
    print("POKEBALL - ATHLETE PROFILE")
    print("=" * 35)

    print(f"Name: {athlete['name'].title()}")
    print(f"ID: {athlete['id']}")
    print(f"Type: {', '.join(athlete['types']).title()}")
    print(f"Height: {athlete['height'] / 10:.1f} m")
    print(f"Weight: {athlete['weight'] / 10:.1f} kg")

    print("\nBASE ATTRIBUTES")
    print("-" * 35)

    for name, value in athlete["stats"].items():
        print(f"{name.title():20} {value}")

    total = sum(athlete["stats"].values())
    print("-" * 35)
    print(f"Total attributes: {total}")


def calculate_player_rating(athlete, sport, position):
    """Calculate an athlete's effectiveness for a sport and position."""
    weights = SPORTS[sport]["positions"][position]
    rating = 0

    for stat, weight in weights.items():
        value = athlete["stats"].get(stat, 0)
        rating += value * weight

    return round(rating, 2)


def recommend_position(athlete, sport):
    """Identify the athlete's strongest playing positions."""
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


def main():
    print("\nWELCOME TO POKEBALL")
    print("Sports Simulation and Intelligence Engine")

    athletes = []

    while True:
        name = input("\nEnter Pokemon name (or 'done' to finish): ").strip().lower()

        if name == "done":
            break

        if not name:
            print("Please enter a valid name.")
            continue

        data = fetch_pokemon(name)

        if data is not None:
            athlete = process_pokemon(data)
            athletes.append(athlete)
            display_athlete(athlete)

            print("\nSOCCER POSITION RATINGS")
            print("-" * 35)

            for position in SPORTS["soccer"]["positions"]:
                rating = calculate_player_rating(
                    athlete, "soccer", position
                )
                print(f"{position}: {rating:.2f}")

            best_positions, highest_rating = recommend_position(
                athlete, "soccer"
            )

            print("\nSCOUTING RECOMMENDATION")
            print("-" * 35)
            print(f"Best position(s): {', '.join(best_positions)}")
            print(f"Highest rating: {highest_rating:.2f}")

    print(f"\nTotal athletes recruited: {len(athletes)}")


if __name__ == "__main__":
    main()
