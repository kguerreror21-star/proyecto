from pathlib import Path
from shutil import copyfile

from django.conf import settings
from django.core.management.base import BaseCommand

from tours_app.models import Tour


class Command(BaseCommand):
    help = "Carga tours iniciales usando las imagenes originales del frontend."

    def handle(self, *args, **options):
        source_dir = settings.BASE_DIR / "static" / "img" / "tours"
        media_dir = settings.MEDIA_ROOT / "tours"
        media_dir.mkdir(parents=True, exist_ok=True)

        data = [
            ("Aventura en Japon", "Japon", "cultural", 565, "tour-1.avif", 7, 2, 4.9),
            ("Escapada romantica en Francia", "Francia", "romance", 520, "tour-2.avif", 5, 2, 4.8),
            ("Ruta historica por Reino Unido", "Reino Unido", "cultural", 450, "tour-3.avif", 6, 3, 4.7),
            ("Sabores de Italia", "Italia", "familiar", 300, "tour-4.avif", 4, 4, 4.6),
            ("Expedicion por Egipto", "Egipto", "aventura", 800, "tour-5.avif", 8, 2, 4.9),
            ("Ciudad y naturaleza en Estados Unidos", "Estados Unidos", "lujo", 500, "tour-6.avif", 5, 4, 4.7),
        ]

        for nombre, ubicacion, categoria, precio, imagen, duracion, cupos, rating in data:
            source = source_dir / imagen
            target = media_dir / imagen
            if source.exists() and not target.exists():
                copyfile(source, target)

            Tour.objects.update_or_create(
                nombre=nombre,
                defaults={
                    "descripcion": (
                        "Disfruta una experiencia cuidadosamente planificada con alojamiento, "
                        "recorridos guiados y momentos libres para explorar el destino a tu ritmo."
                    ),
                    "imagen": f"tours/{Path(imagen).name}",
                    "precio": precio,
                    "ubicacion": ubicacion,
                    "categoria": categoria,
                    "duracion_dias": duracion,
                    "cupos": cupos,
                    "calificacion": rating,
                },
            )

        self.stdout.write(self.style.SUCCESS("Tours iniciales cargados correctamente."))
