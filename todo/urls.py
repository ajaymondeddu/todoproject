
from django.urls import path
from .views import Todo_form, update_task, delete_task

urlpatterns = [
    path('',Todo_form, name="todo"),
    path('update/<int:id>/', update_task, name="update"),
    path('delete/<int:id>/', delete_task, name="delete")
]
