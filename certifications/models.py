from django.db import models
from django.contrib.auth.models import User


class Certification(models.Model):

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    name = models.CharField(max_length=200)

    provider = models.CharField(max_length=200)

    date = models.DateField()

    credential_link = models.URLField(
        blank=True
    )

    def __str__(self):
        return self.name