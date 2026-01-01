from django.urls import path
from .views import todo_list, delete_todo,edit_todo,toggle_complete

urlpatterns = [
    path('', todo_list, name='todo_list'),
    path('delete/<int:id>/', delete_todo, name='delete_todo'),
    path('edit/<int:id>/', edit_todo, name='edit_todo'),
    path('toggle/<int:id>/',toggle_complete, name='toggle_complete'),


]
