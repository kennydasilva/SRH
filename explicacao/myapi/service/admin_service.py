from myapi.model.user import Admin, Utilizador

class AdminService:

    @staticmethod
    def criar_admin(nome, email, password):

        utilizador =Utilizador.objects.create_user(
            username=email,
            email=email,
            password=password,
            nome=nome,
            role="ADMIN",
            estado="ATIVO"
        )


        admin= Admin.objects.create(
            utilizador=utilizador,
        )

        return admin
    

    @staticmethod
    def listar_admins():
        return Admin.objects.all()
    

    @staticmethod
    def obter_admin_por_id(id): 

        admin=None
        try:  
            admin=Admin.objects.get(utilizador__id=id)
        except Admin.DoesNotExist:
            return None

        return admin
    
    @staticmethod
    def eliminar_admin(id):

        admin=None
        try:  
            admin=Admin.objects.get(utilizador__id=id)
        except Admin.DoesNotExist:
            return False

        admin.utilizador.delete()
        admin.delete()

        return True
    

    @staticmethod
    def actualizar_admin(id, nome, email, password, estado):

        admin=None
        try:  
            admin=Admin.objects.get(utilizador__id=id)
        except Admin.DoesNotExist:
            return None

        print("Novo nome:", nome)
        print("nome atual", admin.utilizador.nome)

        utilizador=admin.utilizador
        admin.utilizador.nome=nome
        admin.utilizador.save()
        
        utilizador.email=email
        utilizador.password=password
        utilizador.estado=estado

        try:
            utilizador.save()
            print("nome atual", admin.utilizador.nome)
            admin.save()
        except Exception:
            return None

        return admin