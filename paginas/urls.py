from django.urls import path
from .views import PaginaInicioView, PaginaAcercaView

urlpatterns = [
    path("acerca/", PaginaAcercaView.as_view(), name="acerca"),
    path("", PaginaInicioView.as_view(), name="inicio"),
]