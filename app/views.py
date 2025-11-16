# views.py
from django.shortcuts import render, redirect
from django.contrib import messages

def index(request):
    return render(request, 'app/index.html')

def agregar_al_carrito(request, producto_id):
    carrito = request.session.get('carrito', [])
    carrito.append(producto_id)
    request.session['carrito'] = carrito
    messages.success(request, "Producto agregado al carrito 🛒")
    return redirect('index')

def ver_carrito(request):
    carrito = request.session.get('carrito', [])
    return render(request, 'app/carrito.html', {'carrito': carrito})

def subir_post(request):
    return render(request, 'app/subir_post.html')


def profile(request):
    return render(request, 'app/profile.html')