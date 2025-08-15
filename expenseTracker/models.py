from django.db import models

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

    def __str__(self):
        return f"{self.category} - {self.type} - ${self.amount}"