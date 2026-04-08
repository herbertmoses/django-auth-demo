from django.urls import path
from . import views

urlpatterns = [
    path('', views.home),
    path('login/', views.login_view, name='login'),
    path('register/', views.register_view, name='register'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('logout/', views.logout_view, name='logout'),

    path("tasks/", views.tasks, name="tasks"),
    path("add-task/", views.add_task, name="add_task"),
]