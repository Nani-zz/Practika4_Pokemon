from django.test import TestCase
from .models import TeamPokemon


class TeamPokemonTests(TestCase):
    def test_pokemon_name_is_saved(self):
        pokemon = TeamPokemon.objects.create(name="pikachu")
        self.assertEqual(str(pokemon), "pikachu")

    def test_team_page_loads(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Менеджер команды Pokémon")
