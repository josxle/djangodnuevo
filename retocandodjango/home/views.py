import random
from django.shortcuts import render

from .models import Pokemon
from .forms import PokemonForm


def index(request):
    return render(request, "home/index.html")

###############

def poke(request):
    r = random.randint(5, 50)

    context = {
        "msg": "lol xD",
        "variable": r * 2
        }
    return render(request, "poke/pokemons.html", context)

######################

def list(request):
    context = {
        "list_poke": Pokemon.objects.all()
    }
    return render(request, "poke/list.html", context)

def create(request):
    form = PokemonForm(request.POST or None)
    error = None

    if request.method == "POST":
        if form.is_valid():
            form.save()
            form = PokemonForm()
            error = "¡Pokémon creado con éxito!"
        else:
            error = "Algo salió mal con los datos introducidos :/"
    
    context = {
        "form": form,
        "messaje": error
    }
    return render(request, "poke/create.html", context)


def detail(request, id):
    queryset = Pokemon.objects.get(id=id)
    context = {
        "object": queryset
    }
    return render(request, "poke/detail.html", context)