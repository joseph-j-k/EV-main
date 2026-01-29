from django.shortcuts import render,redirect
from Guest.models import *
 # Create your views here.
def Homepage(request):
    return render(request, 'ParkingStation/Homepage.html')

def my_profile(request):
    data = ParkingStation.objects.get(id=request.session["pkid"])
    return render(request, "ParkingStation/MyProfile.html", {'data': data})

def edit_profile(request):
    prodata = ParkingStation.objects.get(id=request.session["pkid"])
    if request.method == "POST":
        prodata.parkingstation_name = request.POST.get('txtname')
        prodata.parkingstation_email = request.POST.get('txtemail')
        prodata.parkingstation_address = request.POST.get('txtaddress')
        prodata.save()
        return render(request, "ParkingStation/EditProfile.html", {'msg': "Profile Updated", 'prodata': prodata})
    return render(request, "ParkingStation/EditProfile.html", {'prodata': prodata})

def change_password(request):
    if request.method == "POST":
        ccount = ParkingStation.objects.filter(id=request.session["pkid"], parkingstation_password=request.POST.get('txtcurpass')).count()
        if ccount > 0:
            if request.POST.get('txtnewpass') == request.POST.get('txtconpass'):
                stationdata = ParkingStation.objects.get(id=request.session["pkid"], parkingstation_password=request.POST.get('txtcurpass'))
                stationdata.parkingstation_password = request.POST.get('txtnewpass')
                stationdata.save()
                return render(request, "ParkingStation/ChangePassword.html", {'msg': "Password Updated"})
            else:
                return render(request, "ParkingStation/ChangePassword.html", {'msg1': "Error in confirm Password"})
        else:
            return render(request, "ParkingStation/ChangePassword.html", {'msg1': "Error in current password"})
    return render(request, "ParkingStation/ChangePassword.html")



def add_slot(request):
    types = Type.objects.all()
    prodata = ParkingStation.objects.get(id=request.session["pkid"])
    slots= Slot.objects.filter(slot_parkingstation=prodata)

    if request.method == "POST":
        slot_type = Type.objects.get(id=request.POST.get('sel_type'))
        slot_price = request.POST.get('txtprice')
        Slot.objects.create(slot_type=slot_type,slot_price=slot_price,slot_parkingstation=prodata)
        return redirect("ParkingStation:add_slot")
    return render(request, "ParkingStation/AddSlot.html", {'slots': slots,"types":types})



def delete_slot(request, sid):
    Slot.objects.get(id=sid).delete()
    return redirect("ParkingStation:add_slot")
