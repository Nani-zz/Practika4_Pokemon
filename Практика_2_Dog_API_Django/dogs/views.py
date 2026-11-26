import requests
from django.shortcuts import render
from django.views.decorators.http import require_GET

API_URL = "https://dog.ceo/api"


def get_breeds() -> tuple[list[str], dict[str, list[str]]]:
    """Возвращает список пород и исходный словарь пород Dog CEO API."""
    response = requests.get(f"{API_URL}/breeds/list/all", timeout=15)
    response.raise_for_status()
    data = response.json()
    if data.get("status") != "success":
        raise ValueError("Dog API не вернул список пород")

    breeds = []
    breed_map = data["message"]
    for breed, sub_breeds in sorted(breed_map.items()):
        if sub_breeds:
            breeds.extend(f"{breed}/{sub_breed}" for sub_breed in sorted(sub_breeds))
        else:
            breeds.append(breed)
    return breeds, breed_map


def get_dog_image(breed: str, breed_map: dict[str, list[str]]) -> dict:
    """Получает одну фотографию выбранной породы."""
    parts = [part.strip().lower() for part in breed.split("/") if part.strip()]
    if not parts or len(parts) > 2:
        return {"breed": breed, "error": "Неверное название породы."}

    main_breed = parts[0]
    if main_breed not in breed_map:
        return {"breed": breed, "error": "Такая порода не найдена в Dog API."}

    if len(parts) == 2 and parts[1] not in breed_map[main_breed]:
        return {"breed": breed, "error": "Такая разновидность породы не найдена."}

    api_path = "/".join(parts)
    try:
        response = requests.get(
            f"{API_URL}/breed/{api_path}/images/random", timeout=15
        )
        response.raise_for_status()
        data = response.json()
        if data.get("status") != "success":
            raise ValueError("API не вернул изображение")
        return {"breed": api_path, "image_url": data["message"]}
    except (requests.RequestException, ValueError):
        return {"breed": api_path, "error": "Не удалось загрузить фотографию."}


@require_GET
def index(request):
    breeds = []
    breed_images = []
    error = ""

    try:
        breeds, breed_map = get_breeds()
        entered_breeds = request.GET.get("breeds", "").strip()
        if entered_breeds:
            names = [name.strip().lower() for name in entered_breeds.split(",") if name.strip()]
            breed_images = [get_dog_image(name, breed_map) for name in names]
    except (requests.RequestException, ValueError, KeyError):
        error = "Не удалось подключиться к Dog API. Проверьте интернет и обновите страницу."

    return render(request, "dogs/index.html", {
        "breeds": breeds,
        "breed_images": breed_images,
        "entered_breeds": request.GET.get("breeds", ""),
        "error": error,
    })
