from django.urls import path
from rest_framework.routers import DefaultRouter

from myapi.controller.admincontroller import AdminViewSet

from django.conf import settings
from django.conf.urls.static import static

router = DefaultRouter()
router.register(r"admin", AdminViewSet, basename="admin")


urlpatterns = [

]

urlpatterns += router.urls
