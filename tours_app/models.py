from django.conf import settings
from django.db import models
from django.urls import reverse


class Tour(models.Model):
    CATEGORIAS = [
        ("aventura", "Aventura"),
        ("cultural", "Cultural"),
        ("romance", "Romance"),
        ("familiar", "Familiar"),
        ("lujo", "Lujo"),
    ]

    nombre = models.CharField(max_length=120)
    descripcion = models.TextField()
    imagen = models.ImageField(upload_to="tours/")
    precio = models.DecimalField(max_digits=10, decimal_places=2)
    ubicacion = models.CharField(max_length=120)
    categoria = models.CharField(max_length=30, choices=CATEGORIAS, default="aventura")
    duracion_dias = models.PositiveIntegerField(default=5)
    cupos = models.PositiveIntegerField(default=2)
    calificacion = models.DecimalField(max_digits=3, decimal_places=1, default=4.8)
    creado = models.DateTimeField(auto_now_add=True)
    actualizado = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["nombre"]

    def __str__(self):
        return self.nombre

    def get_absolute_url(self):
        return reverse("tour_detail", kwargs={"pk": self.pk})


class Reserva(models.Model):
    usuario = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    tour = models.ForeignKey(Tour, on_delete=models.CASCADE, related_name="reservas")
    fecha = models.DateField()
    cantidad = models.PositiveIntegerField(default=1)
    creada = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-creada"]

    def __str__(self):
        return f"{self.usuario} - {self.tour}"


class Comentario(models.Model):
    usuario = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    tour = models.ForeignKey(Tour, on_delete=models.CASCADE, related_name="comentarios")
    contenido = models.TextField()
    fecha = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-fecha"]

    def __str__(self):
        return f"Comentario de {self.usuario} en {self.tour}"

# Create your models here.
