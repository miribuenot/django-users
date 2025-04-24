from django.http import HttpResponse
from django.shortcuts import render
from .models import Contenido


def favicon(request):
    img = open('cms/static/favicon.png', "rb")
    ans = img.read()
    img.close()
    return HttpResponse(ans, content_type="image/png")


def manage_petition(request, llave):
    if request.method == "POST":
        return manage_post(request, llave)
    elif request.method == "GET":
        return manage_get(request, llave)
    elif request.method == "PUT":
        return manage_put(request, llave)
    else:
        return render(request, "cms/NotAllowed.html")


def manage_post(request, llave):
    if not request.user.is_authenticated:
        return render(request, "cms/NotAllowed.html")
    valor = request.POST['contenido']
    add_contenido(request, llave, valor)
    return manage_get(request, llave)


def manage_get(request, llave):
    try:
        body = Contenido.objects.get(clave=llave).valor
    except Contenido.DoesNotExist:
        body = "No se ha encontrado el contenido"
    return render(request, "cms/Page.html", {"body": body})


def manage_put(request, llave):
    if not request.user.is_authenticated:
        return render(request, "cms/NotAllowed.html")
    valor = request.body.decode('utf-8')
    add_contenido(request, llave, valor)
    return manage_get(request, llave)


def add_contenido(request, llave, valor):
    try:
        obj = Contenido.objects.get(clave=llave)
        obj.valor = valor
        obj.save()
    except Contenido.DoesNotExist:
        Contenido.objects.create(clave=llave, valor=valor)


def index(request):
    if request.method == "GET":
        return render(request, "cms/Index.html")
    else:
        return render(request, "cms/NotAllowed.html")
