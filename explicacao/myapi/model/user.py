from django.db import models
from django.contrib.auth.models import AbstractUser
from django.utils import timezone


class Utilizador(AbstractUser):

    class Role(models.TextChoices):
        MEDICO = "MEDICO", "medico"
        ENFERMEIRO = "ENFERMEIRO", "enfermeiro"
        RECEPCIONISTA = "RECEPCIONISTA", "recepcionista"
        ADMIN = "ADMIN", "admin"

    class Estado(models.TextChoices):
        ATIVO = "ATIVO", "ativo"
        INATIVO = "INATIVO", "inativo"
        

    nome = models.CharField(max_length=150)
    email = models.EmailField(unique=True)
    role = models.CharField(max_length=20, choices=Role.choices)
    data_registo = models.DateTimeField(auto_now_add=True, null=True)
    ultimo_acesso = models.DateTimeField(auto_now_add=True, null=True)
    estado = models.CharField(
        max_length=20,
        choices=Estado.choices,
        default=Estado.ATIVO
    )


    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = ["username"]

    def __str__(self):
        return self.email
    



    


    
class Admin(models.Model):

    utilizador = models.OneToOneField(
        Utilizador,
        on_delete=models.CASCADE,
        related_name="admin"
    )

    


    def __str__(self):
        return self.utilizador.nome
    

class Medico(models.Model):

    utilizador = models.OneToOneField(
        Utilizador,
        on_delete=models.CASCADE,
        related_name="medico"
    )

    admin=models.ForeignKey(
        Admin,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="medico"
    )

    

    def __str__(self):
        return self.utilizador.nome
    

class Enfermeiro(models.Model):

    utilizador = models.OneToOneField(
        Utilizador,
        on_delete=models.CASCADE,
        related_name="enfermeiro"
    )

    admin=models.ForeignKey(
        Admin,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="enfermeiro"
    )

    def __str__(self):
        return self.utilizador.nome
    


class Recepcionista(models.Model):

    utilizador = models.OneToOneField(
        Utilizador,
        on_delete=models.CASCADE,
        related_name="recepcionista"
    )

    admin=models.ForeignKey(
        Admin,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="recepcionista"
    )

    def __str__(self):
        return self.utilizador.nome
    