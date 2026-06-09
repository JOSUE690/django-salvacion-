from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    # Aquí es donde le decimos que vaya a buscar las rutas a la app 'estudiantes'
    path('estudiantes/', include('estudiantes.urls')),
]