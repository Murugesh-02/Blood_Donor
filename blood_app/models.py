from django.db import models

class Donor(models.Model):
    BLOOD_CHOICES = [
        ('A+', 'A+'), ('A-', 'A-'),
        ('B+', 'B+'), ('B-', 'B-'),
        ('O+', 'O+'), ('O-', 'O-'),
        ('AB+', 'AB+'), ('AB-', 'AB-'),
    ]

    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=15)
    city = models.CharField(max_length=100)
    blood_group = models.CharField(max_length=5, choices=BLOOD_CHOICES)

    def __str__(self):
        return self.name


# Create your models here.
