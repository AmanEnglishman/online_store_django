from django.urls import path
from .views import hello_world, input_response

urlpatterns = [
    path('hello/', hello_world, name='hello_world'),
    path('input/', input_response, name='input_response'),
]