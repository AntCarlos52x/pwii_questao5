from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.

def perfil(request, nome=None):  # nome é opcional
    if nome:
        return HttpResponse(f"Perfil de {nome}")
    else:
        return HttpResponse("Perfil de visitante")
