import requests

API_URL = "https://pokeapi.co/api/v2/pokemon/"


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

    print(f"\nTotal athletes recruited: {len(athletes)}")

if __name__ == "__main__":
    main()
