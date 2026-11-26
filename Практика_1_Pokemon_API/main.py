import requests

API_URL = "https://pokeapi.co/api/v2"


def get_json(url: str) -> dict:
    """Отправляет GET-запрос и возвращает JSON-ответ."""
    response = requests.get(url, timeout=15)
    response.raise_for_status()
    return response.json()


def show_first_20_pokemon() -> None:
    """Получает и выводит имена первых 20 покемонов."""
    data = get_json(f"{API_URL}/pokemon?limit=20")

    print("Первые 20 покемонов:")
    for number, pokemon in enumerate(data["results"], start=1):
        print(f"{number}. {pokemon['name']}")


def show_pokemon_info(name: str) -> None:
    """Получает и выводит информацию о выбранном покемоне."""
    pokemon = get_json(f"{API_URL}/pokemon/{name.strip().lower()}/")

    types = ", ".join(item["type"]["name"] for item in pokemon["types"])
    abilities = ", ".join(
        item["ability"]["name"] for item in pokemon["abilities"]
    )

    print("\nИнформация о покемоне:")
    print(f"Имя: {pokemon['name']}")
    print(f"Тип: {types}")
    print(f"Вес: {pokemon['weight'] / 10:g} кг")
    print(f"Рост: {pokemon['height'] / 10:g} м")
    print(f"Способности: {abilities}")


def main() -> None:
    try:
        show_first_20_pokemon()
        name = input("\nИмя покемона: ").strip()
        if not name:
            print("Имя покемона не введено.")
            return
        show_pokemon_info(name)
    except requests.HTTPError as error:
        if error.response is not None and error.response.status_code == 404:
            print("Покемон с таким именем не найден.")
        else:
            print(f"Ошибка HTTP-запроса: {error}")
    except requests.RequestException as error:
        print(f"Не удалось подключиться к PokéAPI: {error}")
    except (KeyError, TypeError, ValueError) as error:
        print(f"Не удалось обработать ответ API: {error}")


if __name__ == "__main__":
    main()
