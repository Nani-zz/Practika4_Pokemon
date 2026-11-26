from django.db import models


class TeamPokemon(models.Model):
    name = models.CharField(max_length=80, unique=True)
    added_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["name"]
        verbose_name = "Покемон команды"
        verbose_name_plural = "Покемоны команды"

    def __str__(self):
        return self.name
