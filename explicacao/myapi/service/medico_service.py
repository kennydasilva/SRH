from myapi.model.user import Utilizador, Medico


class MedicoService:

    @staticmethod
    def registarMedico(nome, email, password,idAdmin):


        try: 
            admin = Utilizador.objects.get(admin__id=idAdmin)

        
            utilizador =Utilizador.objects.create_user(
                username=email,
                email=email,
                password=password,
                nome=nome,
                role="MEDICO",
                estado="ATIVO"
            )


            medico= Medico.objects.create(
                utilizador=utilizador,
                admin=admin
            )

        except Utilizador.DoesNotExist:
            return None


        try:
            utilizador.save()
            medico.save()
        except Exception:
            return None

        return medico



    @staticmethod
    def listarMedicos():
        return Medico.objects.all()
    

    @staticmethod
    def obterMedicoPorId(id):

        medico=None
        try:
            medico=Medico.objects.get(id=id)
        except Medico.DoesNotExist:
            return None

        return medico

    @staticmethod
    def eliminarMedico(id):

        try:
            medico=Medico.objects.get(id=id)
            medico.delete()
            return True
        except Medico.DoesNotExist:
            return False

    @staticmethod
    def atualizarMedico(id, nome=None, email=None, password=None):

        try:
            medico=Medico.objects.get(id=id)
            utilizador=medico.utilizador

            if nome:
                utilizador.nome=nome
            if email:
                utilizador.email=email
                utilizador.username=email
            if password:
                utilizador.set_password(password)

            utilizador.save()
            medico.save()

            return medico

        except Medico.DoesNotExist:
            return None