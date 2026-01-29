from django.shortcuts import render,redirect
from Guest.models import *
# Create your views here.
def Homepage(request):
    return render(request, 'PowerStation/Homepage.html')

def my_profile(request):
    data = PowerStation.objects.get(id=request.session["pid"])
    return render(request, "PowerStation/MyProfile.html", {'data': data})

def edit_profile(request):
    prodata = PowerStation.objects.get(id=request.session["pid"])
    if request.method == "POST":
        prodata.powerstation_name = request.POST.get('txtname')
        prodata.powerstation_email = request.POST.get('txtemail')
        prodata.powerstation_address = request.POST.get('txtaddress')
        prodata.save()
        return render(request, "PowerStation/EditProfile.html", {'msg': "Profile Updated", 'prodata': prodata})
    return render(request, "PowerStation/EditProfile.html", {'prodata': prodata})

def change_password(request):
    if request.method == "POST":
        ccount = PowerStation.objects.filter(id=request.session["pid"], powerstation_password=request.POST.get('txtcurpass')).count()
        if ccount > 0:
            if request.POST.get('txtnewpass') == request.POST.get('txtconpass'):
                stationdata = PowerStation.objects.get(id=request.session["pid"], powerstation_password=request.POST.get('txtcurpass'))
                stationdata.powerstation_password = request.POST.get('txtnewpass')
                stationdata.save()
                return render(request, "PowerStation/ChangePassword.html", {'msg': "Password Updated"})
            else:
                return render(request, "PowerStation/ChangePassword.html", {'msg1': "Error in confirm Password"})
        else:
            return render(request, "PowerStation/ChangePassword.html", {'msg1': "Error in current password"})
    return render(request, "PowerStation/ChangePassword.html")





def add_slot(request):
    print('hello')
    types = Type.objects.all()
    prodata = PowerStation.objects.get(id=request.session["pid"])
    print(prodata)
    slots= Slot.objects.filter(slot_powerstation=prodata)

    if request.method == "POST":
        slot_type = Type.objects.get(id=request.POST.get('sel_type'))
        slot_price = request.POST.get('txtprice')
        Slot.objects.create(slot_type=slot_type,slot_price=slot_price,slot_powerstation=prodata)
        return redirect("PowerStation:add_slot")
    return render(request, "PowerStation/AddSlot.html", {'slots': slots,"types":types})



def delete_slot(request, sid):
    Slot.objects.get(id=sid).delete()
    return redirect("PowerStation:add_slot")
