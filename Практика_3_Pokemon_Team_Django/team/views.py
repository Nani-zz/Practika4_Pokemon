import requests
from django.db import IntegrityError
from django.shortcuts import redirect, render
from django.views.decorators.http import require_http_methods

from .models import TeamPokemon

API_URL = "https://pokeapi.co/api/v2/pokemon"


def get_pokemon(name: str) -> dict:
    """Получает информацию о покемоне из PokéAPI."""
    response = requests.get(f"{API_URL}/{name.strip().lower()}/", timeout=15)
    response.raise_for_status()
    data = response.json()
    return {
        "name": data["name"],
        "image": data.get("sprites", {}).get("front_default"),
        "types": [item["type"]["name"] for item in data.get("types", [])],
        "weight": data.get("weight", 0) / 10,
        "height": data.get("height", 0) / 10,
        "abilities": [item["ability"]["name"] for item in data.get("abilities", [])],
        "stats": [
            {"name": item["stat"]["name"], "value": item["base_stat"]}
            for item in data.get("stats", [])
        ],
        "total_stats": sum(item["base_stat"] for item in data.get("stats", [])),
    }


def get_team_details() -> tuple[list[dict], list[str]]:
    team = []
    errors = []
    for member in TeamPokemon.objects.all():
        try:
            team.append(get_pokemon(member.name))
        except requests.RequestException:
            errors.append(f"Не удалось загрузить данные для {member.name}.")
        except (KeyError, TypeError, ValueError):
            errors.append(f"Некорректный ответ API для {member.name}.")
    return team, errors


@require_http_methods(["GET", "POST"])
def index(request):
    message = ""
    message_type = "info"
    search_result = None
    battle_result = None

    if request.method == "POST":
        action = request.POST.get("action", "")

        if action == "add":
            name = request.POST.get("name", "").strip().lower()
            if not name:
                message, message_type = "Введите имя покемона.", "error"
            elif TeamPokemon.objects.filter(name=name).exists():
                message, message_type = "Этот покемон уже есть в команде.", "error"
            else:
                try:
                    pokemon = get_pokemon(name)  # Проверяем существование через API.
                    TeamPokemon.objects.create(name=pokemon["name"])
                    message = f"{pokemon['name']} добавлен в команду."
                except requests.HTTPError as error:
                    if error.response is not None and error.response.status_code == 404:
                        message, message_type = "Покемон с таким именем не найден.", "error"
                    else:
                        message, message_type = "Ошибка запроса к PokéAPI.", "error"
                except (requests.RequestException, KeyError, TypeError, ValueError):
                    message, message_type = "Не удалось получить данные из PokéAPI.", "error"

        elif action == "remove":
            name = request.POST.get("name", "").strip().lower()
            deleted, _ = TeamPokemon.objects.filter(name=name).delete()
            if deleted:
                message = f"{name} удалён из команды."
            else:
                message, message_type = "Покемон не найден в команде.", "error"

        elif action == "search":
            name = request.POST.get("name", "").strip().lower()
            try:
                search_result = get_pokemon(name) if name else None
                if not name:
                    message, message_type = "Введите имя для поиска.", "error"
            except requests.HTTPError as error:
                if error.response is not None and error.response.status_code == 404:
                    message, message_type = "Покемон с таким именем не найден.", "error"
                else:
                    message, message_type = "Ошибка запроса к PokéAPI.", "error"
            except (requests.RequestException, KeyError, TypeError, ValueError):
                message, message_type = "Не удалось выполнить поиск. Проверьте подключение к API.", "error"

        elif action == "battle":
            name1 = request.POST.get("pokemon1", "").strip().lower()
            name2 = request.POST.get("pokemon2", "").strip().lower()
            if not name1 or not name2 or name1 == name2:
                message, message_type = "Выберите двух разных покемонов.", "error"
            elif not TeamPokemon.objects.filter(name=name1).exists() or not TeamPokemon.objects.filter(name=name2).exists():
                message, message_type = "Для боя выберите двух покемонов из команды.", "error"
            else:
                try:
                    first = get_pokemon(name1)
                    second = get_pokemon(name2)
                    if first["total_stats"] > second["total_stats"]:
                        winner = first["name"]
                    elif second["total_stats"] > first["total_stats"]:
                        winner = second["name"]
                    else:
                        winner = "Ничья"
                    battle_result = {
                        "first": first,
                        "second": second,
                        "winner": winner,
                    }
                except (requests.RequestException, KeyError, TypeError, ValueError):
                    message, message_type = "Не удалось провести бой: проверьте подключение к PokéAPI.", "error"

    team, team_errors = get_team_details()
    return render(request, "team/index.html", {
        "team": team,
        "team_errors": team_errors,
        "message": message,
        "message_type": message_type,
        "search_result": search_result,
        "battle_result": battle_result,
    })
