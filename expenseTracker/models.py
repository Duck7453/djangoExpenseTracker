from django.db import models
from django.contrib.auth.models import User
# Create your models here.

class BudgetItem(models.Model):
    CATEGORY_CHOICES = [
        ('Giving', 'Giving'),
        ('Savings', 'Savings'),
        ('Housing', 'Housing'),
        ('Transportation', 'Transportation'),
        ('Food', 'Food'),
        ('Personal', 'Personal'),
        ('Lifestyle', 'Lifestyle'),
        ('Health', 'Health'),
        ('Insurance', 'Insurance'),
        ('Debt', 'Debt'),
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
    user = models.ForeignKey("auth.User", on_delete=models.CASCADE)

    # date_added = models.DateTimeField(auto_now_add=True)
    # date_updated = models.DateTimeField(auto_now = True)


    def __str__(self):
        return f"{self.category} - {self.type} - ${self.amount}"