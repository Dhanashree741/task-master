from django.urls import path
from .views import get_tasks, create_tasks, delete_tasks, update_task

urlpatterns = [
    path('tasks/',get_tasks), #when url matches this path, run this function
    path('tasks/create/',create_tasks),
    path('tasks/delete/<int:task_id>/',delete_tasks),
    path('update/<int:task_id>/',update_task),
]
