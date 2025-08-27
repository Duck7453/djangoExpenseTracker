from django.urls import path, include
from . import views
from django.contrib import admin

urlpatterns = [
    path('', views.register, name='home'),
    path('budget/', views.view_planned_budget, name='budget'),
    path('home/', views.home, name="home"),
    path("transactions/", views.view_transactions, name="transactions"),
    path("today/", views.view_today, name="today"),
    path("accounts/", views.register, name="accounts"),
    path("insights/", views.view_insights, name="insights"),
    path("spent/", views.view_spent_budget, name="spent"),
    path("planned/", views.view_planned_budget, name="planned"),
    path("remaining/", views.view_budgetInfo, name="remaining"),
    path("newTrans/", views.view_newTrans_budget, name="newTrans"),
    path("profile/", views.view_profile, name="profile"),
    path("budgetSummary/", views.view_budgetSummary, name="budgetSummary"),
    path('add_planned_item/', views.add_planned_item, name='add_planned_item'),
    path("add_remaining_item/", views.add_remaining_item, name="add_remaining_item"),
    path("add_spent_item/", views.add_spent_item, name="add_spent_item"),
    path("budgetInfo/", views.view_budgetInfo, name="budgetInfo"),
    path("add_income/", views.add_income, name="add_income"),
    path("register/", views.register, name="register"),
    path("user/", include("django.contrib.auth.urls"))
]
