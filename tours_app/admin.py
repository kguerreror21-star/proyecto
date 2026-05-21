from django.contrib import admin

from .models import Comentario, Reserva, Tour


@admin.register(Tour)
class TourAdmin(admin.ModelAdmin):
    list_display = ("nombre", "ubicacion", "categoria", "precio", "cupos")
    list_filter = ("categoria", "ubicacion")
    search_fields = ("nombre", "ubicacion", "descripcion")


@admin.register(Reserva)
class ReservaAdmin(admin.ModelAdmin):
    list_display = ("usuario", "tour", "fecha", "cantidad", "creada")
    list_filter = ("fecha", "tour")
    search_fields = ("usuario__username", "tour__nombre")


@admin.register(Comentario)
class ComentarioAdmin(admin.ModelAdmin):
    list_display = ("usuario", "tour", "fecha")
    search_fields = ("usuario__username", "tour__nombre", "contenido")

# Register your models here.
