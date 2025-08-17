from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import login, logout
from .forms import CustomUserCreationForm, EmailAuthenticationForm



def index(request):
    return render(request, 'index.html')

def ruta_net(request):
    return render(request, 'ruta_net.html')

def register(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()            # ya hace set_password
            login(request, user)          # inicia sesión automáticamente
            messages.success(request, "Registro exitoso. Bienvenido.")
            return redirect('index')
        # si no es válido, el template mostrará errores
    else:
        messages.error(request, "Por favor completa el formulario de registro.")
        form = CustomUserCreationForm()
    return render(request, 'index.html', {'form': form})


def login_view(request):
    """
    Si usas el modal que hace POST a /login/:
    - procesamos el formulario y redirigimos
    """
    if request.method == 'POST':
        form = EmailAuthenticationForm(request.POST)
        if form.is_valid():
            user = form.cleaned_data['user']
            login(request, user)
            messages.success(request, f"Bienvenido {user.first_name}!")
            
            return redirect('index')
        else:
            # form invalid: los errores se pasarán a la template (o si el modal, devolver contexto)
            messages.error(request, f"Usuario o contraseña incorrecta!")
            return render(request, 'index.html', {'form': form})
    else:
        form = EmailAuthenticationForm()
    return render(request, 'login_page.html', {'form': form})


def logout_view(request):
    logout(request)
    messages.info(request, "Has cerrado sesión.")
    return redirect('index')