from django.shortcuts import render, redirect
from django.db.models import Sum
from collections import defaultdict
from django.contrib.auth import login
from .models import BudgetItem
from django.shortcuts import redirect
from django.contrib.auth.decorators import login_required
from django.utils import timezone
from .forms import CustomUserCreationForm
# Create your views here.

def view_home(request):
    return render(request, "expenseTracker/home.html")

def view_budget(request):
    return render(request, "expenseTracker/budget.html")

def view_transactions(request):
    return render(request, "expenseTracker/transactions.html")

def view_today(request):
    return render(request, "expenseTracker/today.html", {"user": request.user})

def view_accounts(request):
    return render(request, "expenseTracker/accounts.html")

def view_insights(request):
    BudgetItem.objects.all().delete() # TEMPORARY CHANGE LATER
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


@login_required
def add_planned_item(request):
    total_planned = round(BudgetItem.objects.filter(user=request.user, type="planned").aggregate(total=Sum('amount'))['total'] or 0, 2)
    total_spent = round(BudgetItem.objects.filter(user=request.user, type="spent").aggregate(total=Sum('amount'))['total'] or 0, 2)
    total_remaining = total_planned - total_spent
    print("checked add_planned_item")
    if request.method == "POST":
        print("POST DATA:", request.POST)
        categories = request.POST.getlist("category")
        descriptions = request.POST.getlist("description")
        amounts = request.POST.getlist("amount")
        for category, notes, amount in zip(categories, descriptions, amounts):
            if notes.strip() or amount.strip():
                BudgetItem.objects.create(
                    category=category,
                    notes=notes,
                    amount=float(amount) if amount else 0,
                    type="planned",
                    user = request.user,
                )
        total_planned = round(BudgetItem.objects.filter(user=request.user, type="planned").aggregate(total=Sum('amount'))['total'] or 0, 2)
        total_spent = round(BudgetItem.objects.filter(user=request.user, type="spent").aggregate(total=Sum('amount'))['total'] or 0, 2)
        total_remaining = total_planned - total_spent
    return render(request, "budget/planned.html", {"total_planned" : total_remaining})

@login_required
def add_remaining_item(request):
    if request.method == "POST":
        category = request.POST.get("category")
        description = request.POST.get("description")
        amount = request.POST.get("amount")

        BudgetItem.objects.create(
            category=category,
            notes=description,
            amount=amount,
            type="remaining",
            user = request.user,
        )

    return redirect("budgetInfo")

@login_required
def add_spent_item(request):
    total_planned = round(BudgetItem.objects.filter(user=request.user, type="planned").aggregate(total=Sum('amount'))['total'] or 0, 2)
    total_spent = round(BudgetItem.objects.filter(user=request.user, type="spent").aggregate(total=Sum('amount'))['total'] or 0, 2)
    total_remaining = total_planned - total_spent
    if request.method == "POST":
        categories = request.POST.getlist("category[]")
        descriptions = request.POST.getlist("description[]")
        amounts = request.POST.getlist("amount[]")
        for category, notes, amount in zip(categories, descriptions, amounts):
            if notes.strip() or amount.strip(): 
                BudgetItem.objects.create(
                    category=category,
                    notes=notes,
                    amount=float(amount) if amount else 0,
                    type="spent",
                    user = request.user,
                )
        total_planned = round(BudgetItem.objects.filter(user=request.user, type="planned").aggregate(total=Sum('amount'))['total'] or 0, 2)
        total_spent = round(BudgetItem.objects.filter(user=request.user, type="spent").aggregate(total=Sum('amount'))['total'] or 0, 2)
        total_remaining = total_planned - total_spent
    return render(request, "budget/spent.html", {"money_left": total_remaining})

@login_required
def add_income(request):
    if request.method == "POST":
        category = request.POST.get("category")
        description = request.POST.get("description")
        amount = request.POST.get("amount")

        BudgetItem.objects.create(
            category="Income",
            notes=description,
            amount=amount,
            type="income",
            user = request.user,
        )

    return redirect("planned")    

def home(request):
    return render(request, "expenseTracker/home.html")

@login_required
def view_budgetInfo(request):
    if request.method == "POST":
        categories = request.POST.getlist("category")
        descriptions = request.POST.getlist("description")
        amounts = request.POST.getlist("amount")
        item_types = request.POST.getlist("type")  
        for category, description, amount, item_type in zip(categories, descriptions, amounts, item_types):
            if description and amount:
                BudgetItem.objects.create(
                    category=category,
                    notes=description,
                    amount=amount,
                    type=item_type,  
                    user = request.user,
                )
    total_planned = round(BudgetItem.objects.filter(user=request.user, type="planned").aggregate(total=Sum('amount'))['total'] or 0, 2)
    total_spent = round(BudgetItem.objects.filter(user=request.user, type="spent").aggregate(total=Sum('amount'))['total'] or 0, 2)
    total_remaining = total_planned - total_spent
    total_income = round(BudgetItem.objects.filter(user=request.user, type="income").aggregate(total=Sum("amount"))['total']or 0, 2)


    income_remaining = total_income - total_spent
    categories = [choice[0] for choice in BudgetItem.CATEGORY_CHOICES]
    category_data = defaultdict(lambda: {"planned": 0, "spent": 0, "remaining": 0})

    for cat in categories:
        planned = BudgetItem.objects.filter(user=request.user, type="planned", category=cat).aggregate(total=Sum("amount"))["total"] or 0
        spent = BudgetItem.objects.filter(user=request.user, type="spent", category=cat).aggregate(total=Sum("amount"))["total"] or 0
        remaining = round(planned - spent, 2)

        category_data[cat]["planned"] = round(planned, 2)
        category_data[cat]["spent"] = round(spent, 2)
        category_data[cat]["remaining"] = remaining

    if request.user.last_login.date() == timezone.localdate():
        pass
    elif request.user.last_login.date() == timezone.localdate() - timezone.timedelta(days = 1):
        request.user.streak_count += 1
    else:
        request.user.streak_count = 1

    return render(request, "budget/budgetInfo.html", {
        "total_planned": total_planned,
        "total_spent": total_spent,
        "total_remaining": total_remaining,
        "category_data": category_data.items(), 
        "user" : request.user,
        "date" : request.user.last_login.date(),
        "streak" : request.user.streak_count,
    })


def register(request):
    if request.method == "POST":
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)  
            return redirect("home")
    else:
        form = CustomUserCreationForm()
    return render(request, "expenseTracker/register.html", {"form": form})

