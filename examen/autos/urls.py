from django.urls import path
from .views import lista_de_autos

urlpatterns = [
    path('', lista_de_autos, name='autos'),
]