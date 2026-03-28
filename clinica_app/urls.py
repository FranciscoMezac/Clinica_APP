from django.urls import path
from django.contrib.auth.views import LogoutView
from .views import (IngresoView, PanelControlView, 
PacienteCreateView, PacienteListView, PacienteUpdateView, PacienteDeleteView,
DoctorCreateView, DoctorListView, DoctorUpdateView, DoctorDeleteView,
HoraMedicaCreateView, HoraMedicaListView, HoraMedicaUpdateView, HoraMedicaDeleteView)
# Nombramos la aplicación para organizar mejor las rutas (Buenas prácticas)
app_name = 'clinica' 

urlpatterns = [
    # La ruta vacía '' será la página principal. La conectamos al Login.
    path('', IngresoView.as_view(), name='login'),
    
    # La ruta '/panel/' cargará nuestro panel de control protegido
    path('panel/', PanelControlView.as_view(), name='panel_control'),

    # Aprovechamos de agregar la ruta para cerrar sesión
    path('logout/', LogoutView.as_view(next_page='clinica:login'), name='logout'),
    path('paciente/nuevo/', PacienteCreateView.as_view(), name='crear_paciente'),
    path('pacientes/', PacienteListView.as_view(), name='listar_pacientes'),
    # Rutas para modificar y eliminar (nota el <int:pk> que captura el ID del paciente)
    path('paciente/<int:pk>/editar/', PacienteUpdateView.as_view(), name='editar_paciente'),
    path('paciente/<int:pk>/eliminar/', PacienteDeleteView.as_view(), name='eliminar_paciente'),
    # --- RUTAS PARA DOCTORES ---
    path('doctor/nuevo/', DoctorCreateView.as_view(), name='crear_doctor'),
    path('doctores/', DoctorListView.as_view(), name='listar_doctores'),
    path('doctor/<int:pk>/editar/', DoctorUpdateView.as_view(), name='editar_doctor'),
    path('doctor/<int:pk>/eliminar/', DoctorDeleteView.as_view(), name='eliminar_doctor'),
    # --- RUTAS PARA HORAS MÉDICAS ---
    path('hora/nueva/', HoraMedicaCreateView.as_view(), name='crear_hora'),
    path('horas/', HoraMedicaListView.as_view(), name='listar_horas'),
    path('hora/<int:pk>/editar/', HoraMedicaUpdateView.as_view(), name='editar_hora'),
    path('hora/<int:pk>/eliminar/', HoraMedicaDeleteView.as_view(), name='eliminar_hora'),
]