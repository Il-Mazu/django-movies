from django.contrib.auth import get_user_model
from django.db import models

USER = get_user_model()


class Movie(models.Model):
    title = models.CharField(max_length=250)
    subtitle = models.CharField(max_length=250, null=True, blank=True)
    director = models.CharField(max_length=100)
    description = models.CharField(max_length=1000)
    owner = models.ForeignKey(
        USER,
        on_delete=models.PROTECT,
        default=None,
        null=True,
    )

    def __str__(self):
        return self.title
