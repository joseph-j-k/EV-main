
from django.urls import path
from Admin import views
app_name = "Admin"


urlpatterns = [
    path('Homepage/',views.Homepage,name='Homepage'),
     path('adminpage/', views.AdminPage, name='AdminPage'),
    path('deleteAdmin/<int:did>/', views.deleteAdmin, name='deleteAdmin'),
    path('updateAdmin/<int:eid>/', views.updateAdmin, name='updateAdmin'),

     # Brand URLs
    path('brand/', views.BrandPage, name='BrandPage'),
    path('deleteBrand/<int:bid>/', views.deleteBrand, name='deleteBrand'),
    path('updateBrand/<int:bid>/', views.updateBrand, name='updateBrand'),

    # Type URLs
    path('type/', views.TypePage, name='TypePage'),
    path('deleteType/<int:tid>/', views.deleteType, name='deleteType'),
    path('updateType/<int:tid>/', views.updateType, name='updateType'),

# PowerStation (Charging Station) URLs
    path('charging-station-verification/', views.ChargingStationVerification, name='ChargingStationVerification'),
    path('charging-station-accepted/', views.ChargingStationAccepted, name='ChargingStationAccepted'),
    path('charging-station-rejected/', views.ChargingStationRejected, name='ChargingStationRejected'),
    path('accept-charging-station/<int:station_id>/', views.acceptChargingStation, name='acceptChargingStation'),
    path('reject-charging-station/<int:station_id>/', views.rejectChargingStation, name='rejectChargingStation'),

    # ServiceStation URLs
    path('service-station-verification/', views.ServiceStationVerification, name='ServiceStationVerification'),
    path('service-station-accepted/', views.ServiceStationAccepted, name='ServiceStationAccepted'),
    path('service-station-rejected/', views.ServiceStationRejected, name='ServiceStationRejected'),
    path('accept-service-station/<int:station_id>/', views.acceptServiceStation, name='acceptServiceStation'),
    path('reject-service-station/<int:station_id>/', views.rejectServiceStation, name='rejectServiceStation'),

    # ParkingStation URLs
    path('parking-station-verification/', views.ParkingStationVerification, name='ParkingStationVerification'),
    path('parking-station-accepted/', views.ParkingStationAccepted, name='ParkingStationAccepted'),
    path('parking-station-rejected/', views.ParkingStationRejected, name='ParkingStationRejected'),
    path('accept-parking-station/<int:station_id>/', views.acceptParkingStation, name='acceptParkingStation'),
    path('reject-parking-station/<int:station_id>/', views.rejectParkingStation, name='rejectParkingStation'),
]
