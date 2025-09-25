from django.urls import path,include
from .views import*
 
urlpatterns = [
    path('products', product_page, name='product'),
    path('signin', signin_page, name='signin'),   # ✅ spelling correct
    path('login', login_page, name='login'),
    path('signin_handler',signin_handler,name='signin_handler'),
    path('login_handler',login_handler,name='login_handler')
]
