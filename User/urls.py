
from django.urls import path
from User import views

app_name = 'User'
urlpatterns = [
    path('Homepage/',views.Homepage,name='Homepage'),
    path('myprofile/', views.my_profile, name='my_profile'),
    path('editprofile/', views.edit_profile, name='edit_profile'),
    path('changepassword/', views.change_password, name='change_password'),


    # User-facing URLs for Accepted Stations
    path('view-charging-station/', views.ViewChargingStation, name='ViewChargingStation'),
    path('view-service-station/', views.ViewServiceStation, name='ViewServiceStation'),
    path('view-parking-station/', views.ViewParkingStation, name='ViewParkingStation'),


    path('complaints/', views.complaint_page, name='complaint_page'),
    path('complaint/delete/<int:complaint_id>/', views.delete_complaint, name='delComplaint'),


    path('view-slot/<int:cid>', views.ViewChargingSlot, name='ViewChargingSlot'),

  
    path('book-charging-slot/', views.book_charging_slot, name='bookChargingSlot'),  # No <int:slot_id>
    path('my-bookings/', views.my_bookings, name='my_bookings'),
    path('payment/<int:booking_id>', views.payment, name='payment'),

]
