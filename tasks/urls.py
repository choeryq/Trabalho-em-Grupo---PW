from django.urls import path
from . import views

app_name = 'tasks'

urlpatterns = [
    path('', views.home, name='home'),
    path('task/create/', views.task_create, name='task_create'),
    path('task/<int:pk>/toggle/', views.task_toggle, name='task_toggle'),
    path('task/<int:pk>/delete/', views.task_delete, name='task_delete'),
    path('signup/', views.signup, name='signup'),
]
