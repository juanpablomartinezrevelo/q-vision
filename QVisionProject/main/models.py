from django.db import models
from django.contrib.auth.models import (
    AbstractBaseUser, BaseUserManager, PermissionsMixin
)
from django.core.validators import RegexValidator
from django.utils import timezone

# Create your models here.

#validor para nombre/apellido (solo permite letras y espacios)
name_validator = RegexValidator(
    regex=r'^[a-zA-Z\s]+$',
    message='El nombre solo puede contener letras y espacios.',
    code='invalid_name'
)

class CustomUserManager(BaseUserManager):
    def create_user(self,email, first_name, last_name, password=None, **extra_fields):
        if not email:
            raise ValueError('El email es obligatorio')
        email = self.normalize_email(email)
        user = self.model(email=email, first_name=first_name, last_name=last_name, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user
    def create_superuser(self, email, first_name, last_name, password=None, **extra_fields):
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)

        if extra_fields.get('is_staff') is not True:
            raise ValueError('El superusuario debe tener is_staff=True.')
        if extra_fields.get('is_superuser') is not True:
            raise ValueError('El superusuario debe tener is_superuser=True.')

        return self.create_user(email, first_name, last_name, password, **extra_fields)

class CustomUser(AbstractBaseUser, PermissionsMixin):
    id=models.BigAutoField(primary_key=True)
    email = models.EmailField('Correo Electronico', unique=True)
    first_name = models.CharField('Nombre', max_length=30, validators=[name_validator])
    last_name = models.CharField('Apellido', max_length=30, validators=[name_validator])
    is_staff = models.BooleanField('Personal', default=False)
    is_active = models.BooleanField('Activo', default=True)
    date_joined = models.DateTimeField('Fecha de Registro', default=timezone.now)

    objects = CustomUserManager()

    USERNAME_FIELD = 'email'            # El campo que se usará para el inicio de sesión(Autenticación por correo) 
    REQUIRED_FIELDS = ['first_name', 'last_name']  # Campos obligatorios al crear un superusuario

    class Meta:
        verbose_name = 'Usuario'
        verbose_name_plural = 'Usuarios'
        ordering = ['-date_joined']
    def __str__(self):
        return f'{self.first_name} {self.last_name} ({self.email})'   