from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, DetailView, ListView, UpdateView

from .forms import ComentarioForm, RegisterForm, ReservaForm, TourForm
from .models import Reserva, Tour


def home(request):
    tours = Tour.objects.all()[:3]
    return render(request, "home.html", {"tours": tours})


class TourListView(ListView):
    model = Tour
    template_name = "tours.html"
    context_object_name = "tours"
    paginate_by = 6

    def get_queryset(self):
        queryset = Tour.objects.all()
        q = self.request.GET.get("q")
        categoria = self.request.GET.get("categoria")
        if q:
            queryset = queryset.filter(
                Q(nombre__icontains=q) | Q(ubicacion__icontains=q) | Q(descripcion__icontains=q)
            )
        if categoria:
            queryset = queryset.filter(categoria=categoria)
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["categorias"] = Tour.CATEGORIAS
        return context


class TourDetailView(DetailView):
    model = Tour
    template_name = "detail.html"
    context_object_name = "tour"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["reserva_form"] = ReservaForm()
        context["comentario_form"] = ComentarioForm()
        return context


class StaffRequiredMixin(LoginRequiredMixin, UserPassesTestMixin):
    def test_func(self):
        return self.request.user.is_staff


class TourCreateView(StaffRequiredMixin, CreateView):
    model = Tour
    form_class = TourForm
    template_name = "tours/tour_form.html"

    def form_valid(self, form):
        messages.success(self.request, "Tour creado correctamente.")
        return super().form_valid(form)


class TourUpdateView(StaffRequiredMixin, UpdateView):
    model = Tour
    form_class = TourForm
    template_name = "tours/tour_form.html"

    def form_valid(self, form):
        messages.success(self.request, "Tour actualizado correctamente.")
        return super().form_valid(form)


class TourDeleteView(StaffRequiredMixin, DeleteView):
    model = Tour
    template_name = "tours/tour_confirm_delete.html"
    success_url = reverse_lazy("tours")

    def form_valid(self, form):
        messages.success(self.request, "Tour eliminado correctamente.")
        return super().form_valid(form)


def about(request):
    return render(request, "about.html")


def contact(request):
    if request.method == "POST":
        messages.success(request, "Gracias por escribirnos. Te contactaremos pronto.")
        return redirect("contact")
    return render(request, "contact.html")


def register(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, "Cuenta creada correctamente. Bienvenido a Adventurero.")
            return redirect("home")
    else:
        form = RegisterForm()
    return render(request, "register.html", {"form": form})


def reservar_tour(request, pk):
    tour = get_object_or_404(Tour, pk=pk)
    if not request.user.is_authenticated:
        messages.info(request, "Inicia sesion para reservar este tour.")
        return redirect(f"{reverse_lazy('login')}?next={tour.get_absolute_url()}")
    form = ReservaForm(request.POST)
    if form.is_valid():
        reserva = form.save(commit=False)
        reserva.usuario = request.user
        reserva.tour = tour
        reserva.save()
        messages.success(request, "Reserva registrada correctamente.")
    else:
        messages.error(request, "Revisa la fecha y cantidad de viajeros.")
    return redirect(tour.get_absolute_url())


def comentar_tour(request, pk):
    tour = get_object_or_404(Tour, pk=pk)
    if not request.user.is_authenticated:
        messages.info(request, "Inicia sesion para comentar.")
        return redirect(f"{reverse_lazy('login')}?next={tour.get_absolute_url()}")
    form = ComentarioForm(request.POST)
    if form.is_valid():
        comentario = form.save(commit=False)
        comentario.usuario = request.user
        comentario.tour = tour
        comentario.save()
        messages.success(request, "Comentario publicado.")
    return redirect(tour.get_absolute_url())


class ReservaListView(LoginRequiredMixin, ListView):
    model = Reserva
    template_name = "reservas.html"
    context_object_name = "reservas"

    def get_queryset(self):
        return Reserva.objects.filter(usuario=self.request.user).select_related("tour")

# Create your views here.
