from django.shortcuts import render,redirect
from django.contrib import messages
from Guest.models import *
from .models import *
from django.utils import timezone
# Create your views here.
def Homepage(request):
    return render(request, 'User/Homepage.html')

def my_profile(request):
    if "uid" not in request.session:
        messages.error(request, "Please login to view your profile.")
        return redirect("Guest:Login")
    data = User.objects.get(id=request.session["uid"])
    return render(request, "User/MyProfile.html", {'data': data})

def edit_profile(request):
    if "uid" not in request.session:
        messages.error(request, "Please login to edit your profile.")
        return redirect("Guest:Login")
    prodata = User.objects.get(id=request.session["uid"])
    if request.method == "POST":
        prodata.user_name = request.POST.get('txtname')
        prodata.user_email = request.POST.get('txtemail')
        prodata.user_address = request.POST.get('txtaddress')
        prodata.save()
        messages.success(request, "Profile Updated")
        return render(request, "User/EditProfile.html", {'prodata': prodata})
    return render(request, "User/EditProfile.html", {'prodata': prodata})

def change_password(request):
    if "uid" not in request.session:
        messages.error(request, "Please login to change your password.")
        return redirect("Guest:Login")
    if request.method == "POST":
        ccount = User.objects.filter(id=request.session["uid"], user_password=request.POST.get('txtcurpass')).count()
        if ccount > 0:
            if request.POST.get('txtnewpass') == request.POST.get('txtconpass'):
                userdata = User.objects.get(id=request.session["uid"], user_password=request.POST.get('txtcurpass'))
                userdata.user_password = request.POST.get('txtnewpass')
                userdata.save()
                messages.success(request, "Password Updated")
                return redirect("User:my_profile")
            else:
                messages.error(request, "Error in confirm password")
                return render(request, "User/ChangePassword.html")
        else:
            messages.error(request, "Error in current password")
            return render(request, "User/ChangePassword.html")
    return render(request, "User/ChangePassword.html")





# List Accepted charging stations
def ViewChargingStation(request):
    ChargingStationData = PowerStation.objects.filter(powerstation_status=1)
    return render(request, "User/ViewChargingStation.html", {"ChargingStationData": ChargingStationData})






# List Accepted charging stations
def ViewServiceStation(request):
    ServiceStationData = ServiceStation.objects.filter(servicestation_status=1)
    return render(request, "User/ViewServiceStation.html", {"ServiceStationData": ServiceStationData})




# List pending parking stations
def ViewParkingStation(request):
    ParkingStationData = ParkingStation.objects.filter(parkingstation_status=1)
    return render(request, "User/ViewParkingStation.html", {"ParkingStationData": ParkingStationData})



def complaint_page(request):
    # Handle POST request (form submission)
    if request.method == "POST":
        title = request.POST.get('txttitle')
        content = request.POST.get('txtcomplaint')
        
        if title and content:
            # Create new complaint
            complaint = Complaint(
                complaint_title=title,
                complaint_content=content,
                complaint_user=request.session["uid"],
            )
            complaint.save()
            messages.success(request, "Complaint submitted successfully!")
            return redirect('User:complaint_page')
        else:
            messages.error(request, "Please fill in all required fields.")

    # Get all complaints for the current user
    complaints = Complaint.objects.filter(complaint_user=request.session["uid"])
    
    
    return render(request, 'User/Complaint.html', {'data': complaints})

def delete_complaint(request, complaint_id):
    try:
        # Get the complaint and ensure it belongs to the current user
        complaint = Complaint.objects.get(id=complaint_id, complaint_user=request.user)
        complaint.delete()
        messages.success(request, "Complaint deleted successfully!")
    except Complaint.DoesNotExist:
        messages.error(request, "Complaint not found or you don't have permission to delete it.")
    
    return redirect('User:complaint_page')

def ViewChargingSlot(request, cid):
    try:
        chargingStationId = PowerStation.objects.get(id=cid)
        ChargingSlotData = Slot.objects.filter(slot_powerstation=chargingStationId)
        
        if not ChargingSlotData.exists():
            booked_dates_list = []
        else:
            booked_dates = BookingCharging.objects.filter(
                bookingcharging_slot__in=ChargingSlotData
            ).values_list('bookingcharging_for_date', flat=True).distinct()
            
            booked_dates_list = [date.strftime('%Y-%m-%d') for date in booked_dates]
            
        return render(request, "User/BookChargingSlot.html", {
            "ChargingSlotData": ChargingSlotData,
            "booked_dates": booked_dates_list
        })
    except PowerStation.DoesNotExist:
        return render(request, "User/BookChargingSlot.html", {
            "ChargingSlotData": [],
            "booked_dates": []
        })

def book_charging_slot(request):  # Removed slot_id parameter
    if "uid" not in request.session:
        messages.error(request, "Please login to book a slot.")
        return redirect("Guest:Login")
    
    if request.method == "POST":
        slot_id = request.POST.get("slot_id")
        booking_date = request.POST.get("booking_date")
        
        if not slot_id or not booking_date:
            messages.error(request, "Missing required fields.")
            return redirect("User:ViewChargingStation")
        
        try:
            slot = Slot.objects.get(id=slot_id)
            if not slot.slot_powerstation:
                messages.error(request, "This slot is not available for charging.")
                return redirect("User:ViewChargingStation")
            
            user = User.objects.get(id=request.session["uid"])
            booking = BookingCharging(
                bookingcharging_for_date=booking_date,
                bookingcharging_slot=slot,
                bookingcharging_amount=slot.slot_price,
                bookingcharging_status='Pending',
                bookingcharging_user=user
            )
            booking.save()
            messages.success(request, "Charging slot booked successfully!")
            return redirect("User:payment", booking.id)
        
        except Slot.DoesNotExist:
            messages.error(request, "Invalid slot selected.")
            return redirect("User:ViewChargingStation")
        except Exception as e:
            print(e)
            messages.error(request, f"An error occurred: {str(e)}")
            return redirect("User:ViewChargingStation")
    
    # If GET request, redirect back (modal handles this client-side)
    return redirect("User:ViewChargingStation")

def my_bookings(request):
    if "uid" not in request.session:
        messages.error(request, "Please login to view your bookings.")
        return redirect("Guest:Login")
    
    user = User.objects.get(id=request.session["uid"])
    bookings = BookingCharging.objects.filter(bookingcharging_user=user)
    return render(request, "User/MyBookings.html", {"bookings": bookings})


def payment(request, booking_id):
    booking = BookingCharging.objects.get(id=booking_id)
    if request.method == "POST":
        booking.bookingcharging_status = "Paid"
        booking.save()
        messages.success(request, "Payment successful!")
        return redirect("User:my_bookings")
    return render(request, "User/Payment.html")