# Clínica VitalCare - Proyecto Django

Sistema de gestión médica desarrollado con Django y PostgreSQL. Incluye CRUD completo, panel de administración nativo, filtros ORM y pruebas automatizadas.

## Instrucciones de Instalación

1. Clonar el repositorio.
2. Crear un entorno virtual: `python -m venv venv`
3. Activar el entorno virtual:
   - Windows: `venv\Scripts\activate`
   - Mac/Linux: `source venv/bin/activate`
4. Instalar las dependencias: `pip install -r requirements.txt`
5. Crear una base de datos en PostgreSQL llamada `clinica`.
6. Configurar las credenciales de la base de datos en `settings.py` (Usuario y Contraseña).
7. Aplicar las migraciones: `python manage.py migrate`
8. (Opcional) Crear superusuario: `python manage.py createsuperuser`
9. Ejecutar el servidor: `python manage.py runserver`
10. Para ejecutar las pruebas automatizadas: `python manage.py test`