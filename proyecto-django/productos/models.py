from django.db import models

# para poder utilizar timezone.
from django.utils import timezone

# Create your models here.


class Categoria(models.Model):
    nombre = models.CharField(max_length=255)


class Producto(models.Model):
    nombre = models.CharField(max_length=255)
    stock = models.IntegerField()
    puntaje = models.FloatField()
    # CASCADE: elimina el producto.
    # PROTECT: lanza un error al intentar eliminar.
    # RESTRICT: solo elimina la categoria si ya no hay productos dentro de esta.
    # SET_NULL: actualiza a valor nulo.
    # SET_DEFAULT: asigna valor por defecto.
    categoria = models.ForeignKey(
        Categoria,
        on_delete=models.CASCADE
    )

    # esto es para indicar cuando fue creado este producto.
    creado_en = models.DateTimeField(default=timezone.now)
