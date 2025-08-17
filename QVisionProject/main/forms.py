
from django import forms
from django.contrib.auth import get_user_model
from django.core.validators import RegexValidator
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.forms import ReadOnlyPasswordHashField

User = get_user_model()

# Validador para nombres: solo letras y espacios
name_validator = RegexValidator(
    regex=r'^[A-Za-zÁÉÍÓÚáéíóúñÑ\s]+$',
    message='Solo se permiten letras y espacios.'
)

class CustomUserCreationForm(forms.ModelForm):
    """
    Formulario de registro para CustomUser con:
    - email (único)
    - first_name / last_name (sin números)
    - password1 / password2 (confirmación)
    """
    password1 = forms.CharField(
        label='Contraseña',
        strip=False,
        widget=forms.PasswordInput(attrs={'autocomplete': 'new-password'}),
        help_text='Introduce una contraseña segura.'
    )
    password2 = forms.CharField(
        label='Confirmar contraseña',
        widget=forms.PasswordInput(attrs={'autocomplete': 'new-password'}),
        strip=False
    )

    class Meta:
        model = User
        fields = ('email', 'first_name', 'last_name')

    def clean_first_name(self):
        v = self.cleaned_data.get('first_name', '').strip()
        if not v:
            raise forms.ValidationError('El nombre es requerido.')
        if not name_validator.regex.match(v):
            raise forms.ValidationError(name_validator.message)
        return v

    def clean_last_name(self):
        v = self.cleaned_data.get('last_name', '').strip()
        if not v:
            raise forms.ValidationError('El apellido es requerido.')
        if not name_validator.regex.match(v):
            raise forms.ValidationError(name_validator.message)
        return v

    def clean_email(self):
        email = self.cleaned_data.get('email', '').strip().lower()
        if not email:
            raise forms.ValidationError('El correo es requerido.')
        # Verifica unicidad
        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError('Este correo ya está registrado.')
        return email

    def clean_password2(self):
        p1 = self.cleaned_data.get('password1')
        p2 = self.cleaned_data.get('password2')
        if not p1 or not p2:
            raise forms.ValidationError('Ambas contraseñas son requeridas.')
        if p1 != p2:
            raise forms.ValidationError('Las contraseñas no coinciden.')
        return p2

    def save(self, commit=True):
        user = super().save(commit=False)
        # set_password aplica hash
        user.set_password(self.cleaned_data['password1'])
        if commit:
            user.save()
        return user


class EmailAuthenticationForm(forms.Form):
    """
    Formulario simple para login por email.
    (Si usas authenticate con username=email, esto es suficiente)
    """
    email = forms.EmailField(label='Correo', max_length=255)
    password = forms.CharField(label='Contraseña', widget=forms.PasswordInput)

    def clean(self):
        cleaned = super().clean()
        email = cleaned.get('email')
        password = cleaned.get('password')
        if email and password:
            try:
                user = User.objects.get(email__iexact=email)
            except User.DoesNotExist:
                raise forms.ValidationError('Correo o contraseña incorrectos.')
            # Autenticar: para custom user con USERNAME_FIELD='email', authenticate recibe username=email
            from django.contrib.auth import authenticate
            user_auth = authenticate(username=email, password=password)
            if user_auth is None:
                raise forms.ValidationError('Correo o contraseña incorrectos.')
            # opcional: comprobar is_active
            if not user_auth.is_active:
                raise forms.ValidationError('La cuenta no está activa.')
            cleaned['user'] = user_auth
        return cleaned
    
class CustomUserChangeForm(forms.ModelForm):
    password = ReadOnlyPasswordHashField(label="Contraseña",
        help_text="La contraseña está encriptada. Usa el admin para cambiarla.")

    class Meta:
        model = User
        fields = ('email', 'first_name', 'last_name', 'password', 'is_active', 'is_staff')
