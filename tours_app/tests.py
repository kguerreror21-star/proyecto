from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from .models import Reserva, Tour


class TourFlowTests(TestCase):
    def setUp(self):
        self.tour = Tour.objects.create(
            nombre="Aventura en Japon",
            descripcion="Un tour cultural de prueba.",
            imagen="tours/tour-1.avif",
            precio=565,
            ubicacion="Japon",
            categoria="cultural",
        )
        self.user = User.objects.create_user(username="viajero", password="clave-segura-123")

    def test_tour_list_and_detail_render(self):
        response = self.client.get(reverse("tours"))
        self.assertContains(response, self.tour.nombre)

        detail = self.client.get(self.tour.get_absolute_url())
        self.assertContains(detail, self.tour.descripcion)

    def test_authenticated_user_can_reserve(self):
        self.client.login(username="viajero", password="clave-segura-123")
        response = self.client.post(
            reverse("tour_reserve", kwargs={"pk": self.tour.pk}),
            {"fecha": "2026-06-10", "cantidad": 2},
        )
        self.assertRedirects(response, self.tour.get_absolute_url())
        self.assertEqual(Reserva.objects.filter(usuario=self.user, tour=self.tour).count(), 1)

    def test_register_page_creates_user(self):
        response = self.client.post(
            reverse("register"),
            {
                "username": "nuevo",
                "email": "nuevo@example.com",
                "password1": "clave-segura-123",
                "password2": "clave-segura-123",
            },
        )
        self.assertRedirects(response, reverse("home"))
        self.assertTrue(User.objects.filter(username="nuevo").exists())

# Create your tests here.
