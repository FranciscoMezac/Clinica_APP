from django.db import models

# Modelo para el Registro de Paciente
class Paciente(models.Model):
    nombre = models.CharField(max_length=100, verbose_name="Nombre")
    apellido = models.CharField(max_length=100, verbose_name="Apellido")
    edad = models.IntegerField(verbose_name="Edad")
    fecha_nacimiento = models.DateField(verbose_name="Fecha de Nacimiento")

    def __str__(self):
        return f"{self.nombre} {self.apellido}"

# Modelo para el Registro de Doctores
class Doctor(models.Model):
    nombre = models.CharField(max_length=100, verbose_name="Nombre")
    apellido = models.CharField(max_length=100, verbose_name="Apellido")
    edad = models.IntegerField(verbose_name="Edad")
    fecha_nacimiento = models.DateField(verbose_name="Fecha de Nacimiento")
    especialidad = models.CharField(max_length=150, verbose_name="Especialidad")

    def __str__(self):
        return f"Dr/a. {self.nombre} {self.apellido} - {self.especialidad}"

# Modelo para el Registro de Hora (Hora Médica)
class HoraMedica(models.Model):
    # Usamos ForeignKey para relacionar la hora con un Paciente y un Doctor (IdPersona e IdDoctor)
    paciente = models.ForeignKey(Paciente, on_delete=models.CASCADE, verbose_name="Paciente")
    doctor = models.ForeignKey(Doctor, on_delete=models.CASCADE, verbose_name="Doctor")
    fecha = models.DateField(verbose_name="Fecha")
    hora = models.TimeField(verbose_name="Hora")
    motivo = models.TextField(verbose_name="Motivo de la consulta")

    def __str__(self):
        return f"Cita: {self.paciente} con {self.doctor} el {self.fecha}"