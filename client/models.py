from django.db import models
from company.models import Company

class Client(models.Model):
    first_name = models.CharField(max_length=200)
    last_name = models.CharField(max_length=200)
    address = models.TextField()
    contact_number = models.CharField(max_length=10)
    email = models.EmailField()
    dob = models.DateField()
    company = models.ForeignKey(Company, on_delete=models.CASCADE, related_name='clients')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    deleted_at = models.DateTimeField(null=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"