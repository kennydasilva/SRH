from rest_framework.permissions import BasePermission

class IsMedico(BasePermission):
    def has_permission(self, request, view):
        return (
            request.user.is_authenticated
            and request.user.role=="MEDICO"
        )
    

class IsAdmin(BasePermission):

    def has_permission(self, request, view):
        return (
            request.user.is_authenticated
            and request.user.role=="ADMIN"
        )
    
class IsEnfermeiro(BasePermission):

    def has_permission(self, request, view):
        return (
            request.user.is_authenticated
            and request.user.role=="ENFERMEIRO"
        )
    
    
    
class IsRecepcionista(BasePermission):

    def has_permission(self, request, view):
        return (
            request.user.is_authenticated
            and request.user.role=="RECEPCIONISTA"
        )