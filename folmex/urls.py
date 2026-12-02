"""folmex URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""

from django.contrib import admin
from django.urls import path, include
from folmex.views import *
from . import views
from django.shortcuts import redirect

from django.http import JsonResponse

urlpatterns = [
    path("health/", lambda request: JsonResponse({"status": "ok"}), name="health"),
    path("", lambda request: redirect("inicio"), name="home"),
    path("admin/", admin.site.urls),
    path("chatbot/", chatbot, name="chatbot"),
    path("autocomplete/", autocomplete, name="autocomplete"),
    path("estadisticas/", estadisticas, name="estadisticas"),
    path(
        "actualizar_periodo_estadisticas/",
        views.actualizar_periodo_estadisticas,
        name="actualizar_periodo_estadisticas",
    ),
    path("inicio/", views.inicio, name="inicio"),
    path("login/", views.login_view, name="login"),
    path("logout/", views.logout_view, name="logout"),
    path("register/", views.register_view, name="register"),
    path(
        "proyecto_matriz_de_soluciones/",
        views.tralalaero_view,
        name="proyecto_matriz_de_soluciones",
    ),
    path("guardar_solucion/", views.guardar_solucion_endpoint, name="guardar_solucion"),
]
