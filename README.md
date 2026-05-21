# TOURS - Adventurero

Aplicacion web turistica reconstruida con Django a partir del frontend original.

## Funcionalidades

- Templates Django con `base.html` y footer heredado por todas las paginas.
- Listado y detalle de tours desde SQLite.
- CRUD de tours para usuarios administradores.
- Registro, login, logout y sesiones de Django.
- Reservas por usuario autenticado.
- Comentarios por tour.
- Panel admin para tours, reservas y comentarios.
- Carga inicial de tours usando las imagenes originales.

## Instalacion local

```bash
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py seed_tours
python manage.py runserver
```

Luego abre:

```text
http://127.0.0.1:8000/
```

## Pruebas

```bash
python manage.py test
```

## Notas

Los assets originales fueron centralizados en `static/`, las imagenes de tours
usadas por `ImageField` se copian a `media/tours/` con el comando `seed_tours`.
