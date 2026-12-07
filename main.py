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


def main():
    data = fetch_pokemon("pikachu")

    if data is not None:
        print(f"Pokemon: {data['name']}")
        print(f"ID: {data['id']}")


if __name__ == "__main__":
    main()
