from rest_framework.viewsets import ViewSet
from rest_framework.response import Response
from rest_framework import status
from drf_yasg.utils import swagger_auto_schema
from myapi.permissions.permissions import IsAdmin
from myapi.service.admin_service import AdminService
from myapi.serializer.user_serializer import ResponseUserSerializer, CreateUserSerializer
from rest_framework.decorators import action

class AdminViewSet(ViewSet):

    @swagger_auto_schema(
        operation_description="Listar todos os admin",
        responses={200: ResponseUserSerializer(many=True)}
    )
    def list(self, request):
        admin = AdminService.listar_admins()

        data = [
            {
                "id": a.id,
                "nome": a.utilizador.nome,
                "email": a.utilizador.email,
                "estado": a.utilizador.estado,
                "data_registo": a.utilizador.data_registo,
                "ultimo_acesso": a.utilizador.ultimo_acesso
            }
            for a in admin
        ]

        return Response(data)

    



    @swagger_auto_schema(
        operation_description="Criar admin",
        request_body=CreateUserSerializer
    )
    def create(self, request):

        admin = AdminService.criar_admin(
            request.data.get("nome"),
            request.data.get("email"),
            request.data.get("password"),
        )
        

        return Response(
            {"message": "Admin criado", "id": admin.id},
            status=status.HTTP_201_CREATED
        )



    @swagger_auto_schema(
        operation_description="Actualizar dados do admin",
        request_body=CreateUserSerializer,
        responses={
            200: "admin actualizado com sucesso",
            404: "Admin nao encontrado"
        }
    )
    def update(self, request, pk=None):

        AdminService.actualizar_admin(
            pk,
            request.data.get("nome"),
            request.data.get("email"),
            request.data.get("password"),
            request.data.get("estado")
        )

        return Response({"message": "Admin actualizado"})
    



    @swagger_auto_schema(
        operation_description="Apagar um Admin pelo ID",
        responses={
            204: "Admin apagado com sucesso",
            404: "Admin nao encontrado",
            403: "Sem permissao"
        }
    )
    def destroy(self, request, pk=None):

        AdminService.eliminar_admin(pk)

        return Response(status=status.HTTP_204_NO_CONTENT)



    














    