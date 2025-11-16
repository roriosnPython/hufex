from django.contrib.auth.models import AbstractUser
from django.db import models

class Usuario(AbstractUser):
    # Campos adicionales personalizados
    es_vendedor = models.BooleanField(default=False, verbose_name="¿Es vendedor?")
    foto_perfil = models.ImageField(upload_to='perfiles/', null=True, blank=True)
    ubicacion = models.CharField(max_length=100, blank=True)
    descripcion = models.TextField(blank=True)
    telefono = models.CharField(max_length=20, blank=True)

    def __str__(self):
        return self.username