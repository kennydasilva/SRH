from myapi.model.user import Recepcionista, Utilizador


class RecepcionistaService:

    @staticmethod
    def registarRecepcionista(nome, email, password,idAdmin):


        try: 
            admin = Utilizador.objects.get(admin__id=idAdmin)

        
            utilizador =Utilizador.objects.create_user(
                username=email,
                email=email,
                password=password,
                nome=nome,
                role="RECEPCIONISTA",
                estado="ATIVO"
            )


            recepcionista= Recepcionista.objects.create(
                utilizador=utilizador,
                admin=admin
            )

        except Utilizador.DoesNotExist:
            return None


        try:
            utilizador.save()
            recepcionista.save()
        except Exception:
            return None

        return recepcionista



    @staticmethod
    def listarRecepcionistas():
        return Recepcionista.objects.all()
    

    @staticmethod
    def obterRecepcionistaPorId(id):

        recepcionista=None
        try:
            recepcionista=Recepcionista.objects.get(id=id)
        except Recepcionista.DoesNotExist:
            return None

        return recepcionista

    @staticmethod
    def eliminarRecepcionista(id):

        try:
            recepcionista=Recepcionista.objects.get(id=id)
            recepcionista.delete()
            return True
        except Recepcionista.DoesNotExist:
            return False

    @staticmethod
    def atualizarRecepcionista(id, nome=None, email=None, password=None):

        try:
            recepcionista=Recepcionista.objects.get(id=id)
            utilizador=recepcionista.utilizador

            if nome:
                utilizador.nome=nome
            if email:
                utilizador.email=email
                utilizador.username=email
            if password:
                utilizador.set_password(password)

            utilizador.save()
            recepcionista.save()

            return recepcionista

        except Recepcionista.DoesNotExist:
            return None