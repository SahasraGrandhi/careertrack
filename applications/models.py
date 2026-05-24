from django.db import models
from django.contrib.auth.models import User



class Application(models.Model):
    STATUS_CHOICES = [
        ('Applied', 'Applied'),
        ('Interview', 'Interview'),
        ('Rejected', 'Rejected'),
        ('Offer', 'Offer'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE)

    company = models.CharField(max_length=100)
    role = models.CharField(max_length=100)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES)

    applied_date = models.DateField(auto_now_add=True)

    # Reflection
    experience_notes = models.TextField(blank=True)
    strengths = models.TextField(blank=True)
    improvements = models.TextField(blank=True)
    mistakes = models.TextField(blank=True)

    # Links
    application_link = models.URLField(blank=True)
    notes_link = models.URLField(blank=True)

    # Resume tracking
    resume_used = models.CharField(max_length=100, blank=True)

    def __str__(self):
        return f"{self.company} - {self.role}"


class Certification(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    name = models.CharField(max_length=200)
    provider = models.CharField(max_length=200)
    date = models.DateField()
    credential_link = models.URLField(blank=True)

    def __str__(self):
        return self.name