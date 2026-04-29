from myapi.model.user import Enfermeiro, Utilizador


class EnfermeiroService:

    @staticmethod
    def registarEnfermeiro(nome, email, password,idAdmin):


        try: 
            admin = Utilizador.objects.get(admin__id=idAdmin)

        
            utilizador =Utilizador.objects.create_user(
                username=email,
                email=email,
                password=password,
                nome=nome,
                role="ENFERMEIRO",
                estado="ATIVO"
            )


            enfermeiro= Enfermeiro.objects.create(
                utilizador=utilizador,
                admin=admin
            )

        except Enfermeiro.DoesNotExist:
            return None


        try:
            utilizador.save()
            enfermeiro.save()
        except Exception:
            return None

        return enfermeiro



    @staticmethod
    def listarEnfermeiros():
        return Enfermeiro.objects.all()
    

    @staticmethod
    def obterEnfermeiroPorId(id):

        enfermeiro=None
        try:
            enfermeiro=Enfermeiro.objects.get(id=id)
        except Enfermeiro.DoesNotExist:
            return None

        return enfermeiro

    @staticmethod
    def eliminarEnfermeiro(id):

        try:
            enfermeiro=Enfermeiro.objects.get(id=id)
            enfermeiro.delete()
            return True
        except Enfermeiro.DoesNotExist:
            return False

    @staticmethod
    def atualizarEnfermeiro(id, nome=None, email=None, password=None):

        try:
            enfermeiro=Enfermeiro.objects.get(id=id)
            utilizador=enfermeiro.utilizador

            if nome:
                utilizador.nome=nome
            if email:
                utilizador.email=email
                utilizador.username=email
            if password:
                utilizador.set_password(password)

            utilizador.save()
            enfermeiro.save()

            return enfermeiro

        except Enfermeiro.DoesNotExist:
            return None