from django.contrib.auth.views import LoginView, LogoutView
from django.urls import path

from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("tours/", views.TourListView.as_view(), name="tours"),
    path("tours/nuevo/", views.TourCreateView.as_view(), name="tour_create"),
    path("tours/<int:pk>/", views.TourDetailView.as_view(), name="tour_detail"),
    path("tours/<int:pk>/editar/", views.TourUpdateView.as_view(), name="tour_update"),
    path("tours/<int:pk>/eliminar/", views.TourDeleteView.as_view(), name="tour_delete"),
    path("tours/<int:pk>/reservar/", views.reservar_tour, name="tour_reserve"),
    path("tours/<int:pk>/comentar/", views.comentar_tour, name="tour_comment"),
    path("reservas/", views.ReservaListView.as_view(), name="reservas"),
    path("acerca-de/", views.about, name="about"),
    path("contacto/", views.contact, name="contact"),
    path("login/", LoginView.as_view(template_name="registration/login.html"), name="login"),
    path("registro/", views.register, name="register"),
    path("logout/", LogoutView.as_view(), name="logout"),
]
