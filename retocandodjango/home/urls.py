from django.urls import path

from home import views

app_name = "home"

urlpatterns = [
    path('', views.index, name = "index_views"),
    path('poke/', views.poke, name = "poke_views"),
    path('list/', views.list, name = "list_views"),
    path('detail/<int:id>', views.detail, name = "detail_views"),
    path('create/', views.create, name = "create_views"),
]