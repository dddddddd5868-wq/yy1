from django.db import models


class Movie(models.Model):
    title = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    year = models.PositiveIntegerField()
    rating = models.FloatField()

    def __str__(self):
        return self.title
