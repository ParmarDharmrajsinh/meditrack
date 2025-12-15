from django.db import models

# Create your models here.


class Rating(models.Model):
    name = models.CharField(max_length=100)
    stars = models.IntegerField()
    comment = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.stars}★"
