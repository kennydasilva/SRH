from rest_framework import serializers

from myapi import models
from myapi.model.user import Utilizador


class CreateUserSerializer(serializers.Serializer):

    nome = serializers.CharField()
    email = serializers.EmailField()
    password = serializers.CharField()
    



class ResponseUserSerializer(serializers.ModelSerializer):

    nome = serializers.CharField()
    email = serializers.EmailField()
    password = serializers.CharField()
    estado = serializers.CharField()
    data_registo = serializers.DateTimeField()
    ultimo_acesso = serializers.DateTimeField()

    class Meta:
        model = Utilizador
        fields = ['id', 'nome', 'email', 'password', 'estado', 'data_registo', 'ultimo_acesso']


    


