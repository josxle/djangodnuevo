from django.contrib import admin

from .models import Tweets, Pokemon

# Register your models here.

admin.site.register(Tweets)
admin.site.register(Pokemon)