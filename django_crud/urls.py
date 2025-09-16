from django.contrib import admin
from django.urls import path
from peliculas import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),
    path('signup/', views.signup, name='signup'),
    path('peliculas/', views.peliculas, name='peliculas'),
    path('signin/', views.signin, name='signin'),
    path('signout/', views.signout, name='signout'),
    path('peliculas/create/', views.create_peliculas, name='create_peliculas'),
    path('peliculas/<int:pelicula_id>/editar/', views.editar_pelicula, name='editar'),
    path('peliculas/<int:pelicula_id>/eliminar/', views.eliminar_pelicula, name='eliminar'),
    path('peliculas/<int:pelicula_id>/seleccionar/', views.seleccionar_pelicula, name='seleccionar'),
]