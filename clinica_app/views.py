from django.shortcuts import render
from django.contrib.auth.views import LoginView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import TemplateView, CreateView, ListView, UpdateView, DeleteView
from django.urls import reverse_lazy
from .models import Paciente, Doctor, HoraMedica
from .forms import PacienteForm, DoctorForm, HoraMedicaForm
from django.contrib.messages.views import SuccessMessageMixin
from django.db.models import Q
# 1. Lógica del Login
class IngresoView(LoginView):
    # Le indicamos a Django qué archivo HTML debe renderizar para el formulario
    template_name = 'login.html'
    
    # Si un usuario que YA inició sesión intenta entrar al login de nuevo, 
    # esto lo redirigirá automáticamente al panel de control.
    redirect_authenticated_user = True

# 2. Lógica del Panel de Control (Protegido)
# LoginRequiredMixin es el "guardia de seguridad". Si no hay sesión, te manda al login.
class PanelControlView(LoginRequiredMixin, TemplateView):
    template_name = 'panel_control.html'

# Usamos LoginRequiredMixin para que solo los usuarios conectados puedan registrar pacientes
class PacienteCreateView(LoginRequiredMixin,SuccessMessageMixin, CreateView):
    model = Paciente
    form_class = PacienteForm
    template_name = 'paciente_form.html' # El HTML que crearemos en el paso 5
    
    # ¿A dónde vamos después de guardar con éxito? ¡De vuelta al panel!
    # Usamos el namespace 'clinica:' que configuramos antes
    success_url = reverse_lazy('clinica:panel_control')
    success_message = "¡El paciente %(nombre)s %(apellido)s ha sido registrado con éxito!"

# Vista para listar los pacientes registrados
class PacienteListView(LoginRequiredMixin, ListView):
    model = Paciente
    template_name = 'paciente_list.html' # El HTML que crearemos luego

    # 'context_object_name' es el apodo que le daremos a la lista de datos 
    # para poder usarla fácilmente dentro de nuestro archivo HTML usando un ciclo 'for'
    context_object_name = 'pacientes'
    
    def get_queryset(self):
        # 1. Obtenemos todos los pacientes de PostgreSQL
        queryset = super().get_queryset()

        # 2. Capturamos la palabra que el usuario escribió en la barra de búsqueda
        query = self.request.GET.get('q')

        # 3. Si el usuario escribió algo, aplicamos el filtro del ORM
        if query:
            # Usamos __icontains para buscar coincidencias exactas o parciales (ignorando mayúsculas)
            # La 'Q' y el símbolo '|' (OR) nos permiten buscar en el nombre O en el apellido
            queryset = queryset.filter(
                Q(nombre__icontains=query) | 
                Q(apellido__icontains=query)
            )

        return queryset

# Vista para Modificar (Update)
class PacienteUpdateView(LoginRequiredMixin, SuccessMessageMixin, UpdateView):
    model = Paciente
    form_class = PacienteForm
    # ¡Magia! Reutilizamos el mismo archivo HTML que usamos para crear
    template_name = 'paciente_form.html' 
    success_url = reverse_lazy('clinica:listar_pacientes')
    success_message = "¡El paciente %(nombre)s %(apellido)s ha sido actualizado con éxito!"

# Vista para Eliminar (Delete)
class PacienteDeleteView(LoginRequiredMixin, DeleteView):
    model = Paciente
    # Django nos pedirá una página de confirmación antes de borrar
    template_name = 'paciente_confirm_delete.html'
    success_url = reverse_lazy('clinica:listar_pacientes')


# --- CRUD PARA DOCTORES ---

class DoctorCreateView(LoginRequiredMixin, SuccessMessageMixin, CreateView):
    model = Doctor
    form_class = DoctorForm
    template_name = 'doctor_form.html' # HTML que crearemos en breve
    success_url = reverse_lazy('clinica:panel_control')
    success_message = "¡El doctor %(nombre)s %(apellido)s ha sido registrado con éxito!"

class DoctorListView(LoginRequiredMixin, ListView):
    model = Doctor
    template_name = 'doctor_list.html'
    context_object_name = 'doctores' # Usaremos esta palabra en el ciclo 'for'

class DoctorUpdateView(LoginRequiredMixin, SuccessMessageMixin, UpdateView):
    model = Doctor
    form_class = DoctorForm
    template_name = 'doctor_form.html'
    success_url = reverse_lazy('clinica:listar_doctores')
    success_message = "¡Los datos del doctor %(nombre)s %(apellido)s han sido actualizados!"

class DoctorDeleteView(LoginRequiredMixin, DeleteView):
    model = Doctor
    template_name = 'doctor_confirm_delete.html'
    success_url = reverse_lazy('clinica:listar_doctores')

# --- CRUD PARA HORAS MÉDICAS ---

class HoraMedicaCreateView(LoginRequiredMixin, SuccessMessageMixin, CreateView):
    model = HoraMedica
    form_class = HoraMedicaForm
    template_name = 'hora_form.html' # HTML que crearemos en el último paso
    success_url = reverse_lazy('clinica:listar_horas')
    success_message = "¡La hora médica ha sido agendada con éxito!"

class HoraMedicaListView(LoginRequiredMixin, ListView):
    model = HoraMedica
    template_name = 'hora_list.html'
    context_object_name = 'horas'
    
    # Bonus: Ordenamos las horas por fecha y hora para que se vean más ordenadas
    ordering = ['fecha', 'hora'] 

class HoraMedicaUpdateView(LoginRequiredMixin, SuccessMessageMixin, UpdateView):
    model = HoraMedica
    form_class = HoraMedicaForm
    template_name = 'hora_form.html'
    success_url = reverse_lazy('clinica:listar_horas')
    success_message = "¡La hora médica ha sido reagendada/actualizada!"

class HoraMedicaDeleteView(LoginRequiredMixin, DeleteView):
    model = HoraMedica
    template_name = 'hora_confirm_delete.html'
    success_url = reverse_lazy('clinica:listar_horas')