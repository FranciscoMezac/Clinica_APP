from django import forms
from .models import Paciente, Doctor, HoraMedica

class PacienteForm(forms.ModelForm):
    class Meta:
        # 1. Le decimos a Django en qué modelo se basa este formulario
        model = Paciente
        
        # 2. Le indicamos que queremos usar TODOS los campos del modelo
        fields = '__all__' 
        
        # 3. Widgets: Aquí le damos estilo Bootstrap ('form-control') a cada campo
        # y le decimos a la fecha de nacimiento que sea un calendario ('type': 'date')
        widgets = {
            'nombre': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ej: Juan'}),
            'apellido': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ej: Pérez'}),
            'edad': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Ej: 35'}),
            'fecha_nacimiento': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
        }

class DoctorForm(forms.ModelForm):
    class Meta:
        model = Doctor
        fields = '__all__' 
        # Le damos el mismo diseño de Bootstrap que usamos para pacientes
        widgets = {
            'nombre': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ej: Ana'}),
            'apellido': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ej: Gómez'}),
            'edad': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Ej: 42'}),
            'fecha_nacimiento': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'especialidad': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ej: Cardiología'}),
        }

class HoraMedicaForm(forms.ModelForm):
    class Meta:
        model = HoraMedica
        fields = '__all__'
        
        # Le damos estilo Bootstrap. 
        # Nota cómo usamos 'form-select' para los desplegables de Paciente y Doctor, 
        # y 'type': 'time' para que el navegador muestre un reloj en la hora.
        widgets = {
            'paciente': forms.Select(attrs={'class': 'form-select'}),
            'doctor': forms.Select(attrs={'class': 'form-select'}),
            'fecha': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'hora': forms.TimeInput(attrs={'class': 'form-control', 'type': 'time'}),
            'motivo': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Detalle el motivo de la consulta...'}),
        }