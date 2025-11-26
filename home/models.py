from django.db import models

class Contact(models.Model):
    FirstName = models.CharField(max_length=30)
    LastName = models.CharField(max_length=30)
    Email = models.EmailField()
    ContactNumber = models.CharField(max_length=10)

    def __str__(self):
        return f"{self.FirstName} {self.LastName}"
