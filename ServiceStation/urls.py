
from django.urls import path
from ServiceStation import views

app_name = 'ServiceStation' 

urlpatterns = [
    path('Homepage/',views.Homepage,name='Homepage'),
    path('myprofile/', views.my_profile, name='my_profile'),
    path('editprofile/', views.edit_profile, name='edit_profile'),
    path('changepassword/', views.change_password, name='change_password'),
]
