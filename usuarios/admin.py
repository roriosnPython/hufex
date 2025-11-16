from django.contrib import admin

# Register your models here.
from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import Usuario

@admin.register(Usuario)
class UsuarioAdmin(UserAdmin):
    # Campos que se muestran en la lista del panel
    list_display = ('username', 'email', 'first_name', 'last_name', 'es_vendedor', 'is_staff', 'is_active')
    list_filter = ('es_vendedor', 'is_staff', 'is_active', 'groups')

    # Campos y estructura dentro del formulario del usuario
    fieldsets = (
        (None, {'fields': ('username', 'password')}),
        ('Información personal', {'fields': ('first_name', 'last_name', 'email', 'foto_perfil', 'ubicacion', 'descripcion', 'telefono')}),
        ('Permisos', {'fields': ('is_active', 'is_staff', 'is_superuser', 'groups', 'user_permissions')}),
        ('Fechas importantes', {'fields': ('last_login', 'date_joined')}),
        ('Rol', {'fields': ('es_vendedor',)}),
    )

    # Campos usados al crear un nuevo usuario desde el panel
    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('username', 'email', 'password1', 'password2', 'es_vendedor', 'is_staff', 'is_active')}
        ),
    )

    search_fields = ('username', 'email', 'first_name', 'last_name')
    ordering = ('username',)
