from django.db import models
from django.contrib.auth.models import User


class Project(models.Model):
    STATUS_CHOICES = [
        ('Not Started', 'Not Started'),
        ('In Progress', 'In Progress'),
        ('Completed', 'Completed'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE)

    title = models.CharField(max_length=200)
    description = models.TextField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES)

    project_date = models.DateField()

    github_link = models.URLField(blank=True)

    technologies_used = models.TextField(blank=True)
    concepts_learned = models.TextField(blank=True)
    challenges_faced = models.TextField(blank=True)
    learnings = models.TextField(blank=True)

    def __str__(self):
        return self.title