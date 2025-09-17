from django.db import models
from django.contrib.auth.models import AbstractUser
from django.conf import settings
# Create your models here.

class CustomUser(AbstractUser):
    streak_count = models.PositiveBigIntegerField(default = 1)
    
    def __str__(self):
        return self.username
    

class BudgetItem(models.Model):
    CATEGORY_CHOICES = [
        ('Giving', 'Giving'),
        ('Food', 'Food'),
        ('Utilities', 'Utilities'),
        ('Housing', 'Housing'),
        ('Transportation', 'Transportation'),
        ('Insurance', 'Insurance'),
        ('Health', 'Health'),
        ('Debt', 'Debt'),
        ('Lifestyle', 'Lifestyle'),
        ('Savings', 'Savings'),
        ('Income', "Income"),
    ]

    TYPE_CHOICES = [
        ('planned', 'Planned'),
        ('spent', 'Spent'),
        ('remaining', 'Remaining'),
        ('income', 'Income'),
    ]

    category = models.CharField(max_length = 50, choices=CATEGORY_CHOICES)
    amount = models.DecimalField(max_digits = 10, decimal_places=2)
    notes = models.TextField(blank =True, null = True)
    type = models.CharField(max_length=10, choices = TYPE_CHOICES)
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.category} - {self.type} - ${self.amount}"
    
