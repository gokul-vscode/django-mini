from .views import*
from django.urls import path
urlpatterns = [
    path('create/',ProductCRUDoperation.as_view())
]
