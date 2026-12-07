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

def main():
    pokemon_names = ["pikachu", "charizard", "blastoise"]
    athletes = []

    for name in pokemon_names:
        data = fetch_pokemon(name)

        if data is not None:
            athlete = process_pokemon(data)
            athletes.append(athlete)

    for athlete in athletes:
        print(athlete)

    print(f"\nTotal athletes loaded: {len(athletes)}")


if __name__ == "__main__":
    main()
