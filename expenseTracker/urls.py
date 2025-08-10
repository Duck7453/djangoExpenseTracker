from django.urls import path
from . import views

urlpatterns = [
    path('', views.view_home, name='home'),
    path('budget/', views.view_budget, name='budget'),
    path('home/', views.view_home, name="home"),
    path("transactions/", views.view_transactions, name="transactions"),
    path("today/", views.view_today, name="today"),
    path("accounts/", views.view_accounts, name="accounts"),
    path("insights/", views.view_insights, name="insights"),
    path("spent/", views.view_spent_budget, name="spent"),
    path("planned/", views.view_planned_budget, name="planned"),
    path("remaining/", views.view_remaining_budget, name="remaining"),
    path("newTrans/", views.view_newTrans_budget, name="newTrans"),
    path("profile/", views.view_profile, name="profile"),
    path("budgetSummary/", views.view_budgetSummary, name="budgetSummary"),
]
