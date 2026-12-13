from .views import show_main_page
from django.urls import path
urlpatterns = [
    path('', show_main_page, name='main_page'),
]