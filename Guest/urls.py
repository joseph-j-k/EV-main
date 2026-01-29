
from django.urls import path
from Guest import views

app_name = 'Guest'
urlpatterns = [
    path('',views.Homepage,name='Homepage'),
    path('ChargingStation/',views.ChargingStationDef,name='ChargingStation'),
    path('ServiceStation/',views.ServiceStationDef,name='ServiceStation'),
    path('ParkingStation/',views.ParkingStationDef,name='ParkingStation'),
    path('Registration/',views.Registration,name='Registration'),
    path('Login/',views.Login,name='Login'),
]
