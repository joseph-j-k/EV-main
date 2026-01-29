
from django.urls import path
from ParkingStation import views

app_name = 'ParkingStation'
urlpatterns = [
    path('Homepage/',views.Homepage,name='Homepage'),
    path('myprofile/', views.my_profile, name='my_profile'),
    path('editprofile/', views.edit_profile, name='edit_profile'),
    path('changepassword/', views.change_password, name='change_password'),

    path('addslot/', views.add_slot, name='add_slot'),
    path('deleteSlot/<int:sid>', views.delete_slot, name='delete_slot'),



]

