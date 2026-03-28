from django.test import TestCase
from .models import Paciente, Doctor
import datetime

# --- PRUEBAS PARA EL MODELO PACIENTE ---
class PacienteModelTest(TestCase):
    
    # El método setUp se ejecuta antes de cada prueba para preparar los datos [cite: 151]
    def setUp(self):
        self.paciente = Paciente.objects.create(
            nombre='Carlos',
            apellido='Santana',
            edad=45,
            fecha_nacimiento=datetime.date(1979, 5, 20)
        )

    # Cualquier método que empiece con "test_" será ejecutado como una prueba 
    def test_paciente_creacion(self):
        # Validación 1: Verificamos que el objeto creado sea realmente una instancia de Paciente
        self.assertTrue(isinstance(self.paciente, Paciente))

    def test_paciente_campos_texto(self):
        # Validación 2: Verificamos que los textos se guardaron exactamente como se escribieron
        self.assertEqual(self.paciente.nombre, 'Carlos')
        self.assertEqual(self.paciente.apellido, 'Santana')

    def test_paciente_edad_tipo(self):
        # Validación 3: Verificamos que la edad coincida matemáticamente
        self.assertEqual(self.paciente.edad, 45)


# --- PRUEBAS PARA EL MODELO DOCTOR ---
class DoctorModelTest(TestCase):
    
    def setUp(self):
        self.doctor = Doctor.objects.create(
            nombre='Valeria',
            apellido='Rios',
            edad=38,
            fecha_nacimiento=datetime.date(1986, 8, 12),
            especialidad='Neurologia'
        )

    def test_doctor_creacion(self):
        # Validación 1: Verificamos que el objeto creado exista en la base de datos temporal
        self.assertTrue(isinstance(self.doctor, Doctor))

    def test_doctor_especialidad(self):
        # Validación 2: Verificamos el campo exclusivo de los doctores
        self.assertEqual(self.doctor.especialidad, 'Neurologia')

    def test_doctor_mayusculas(self):
        # Validación 3: Verificamos que si convertimos el nombre a mayúsculas, coincida
        self.assertEqual(self.doctor.nombre.upper(), 'VALERIA')