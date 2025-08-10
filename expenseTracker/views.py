from django.shortcuts import render

# Create your views here.

def view_home(request):
    return render(request, "expenseTracker/home.html")

def view_budget(request):
    return render(request, "expenseTracker/budget.html")

def view_transactions(request):
    return render(request, "expenseTracker/transactions.html")

def view_today(request):
    return render(request, "expenseTracker/today.html")

def view_accounts(request):
    return render(request, "expenseTracker/accounts.html")

def view_insights(request):
    return render(request, "expenseTracker/insights.html")

def view_profile(request):
    return render(request, "expenseTracker/profile.html")

def view_budgetSummary(request):
    return render(request, "expenseTracker/budgetSummary.html")

def view_spent_budget(request):
    return render(request, "budget/spent.html")

def view_planned_budget(request):
    return render(request, "budget/planned.html")

def view_remaining_budget(request):
    return render(request, "budget/remaining.html")

def view_newTrans_budget(request):
    return render(request, "budget/newTrans.html")