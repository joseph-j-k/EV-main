from django.shortcuts import render,redirect
from Guest.models import *
# Create your views here.
def Homepage(request):
    return render(request, 'ServiceStation/Homepage.html')

def my_profile(request):
    data = ServiceStation.objects.get(id=request.session["sid"])
    return render(request, "ServiceStation/MyProfile.html", {'data': data})

def edit_profile(request):
    prodata = ServiceStation.objects.get(id=request.session["sid"])
    if request.method == "POST":
        prodata.servicestation_name = request.POST.get('txtname')
        prodata.servicestation_email = request.POST.get('txtemail')
        prodata.servicestation_address = request.POST.get('txtaddress')
        prodata.save()
        return render(request, "ServiceStation/EditProfile.html", {'msg': "Profile Updated", 'prodata': prodata})
    return render(request, "ServiceStation/EditProfile.html", {'prodata': prodata})

def change_password(request):
    if request.method == "POST":
        ccount = ServiceStation.objects.filter(id=request.session["sid"], servicestation_password=request.POST.get('txtcurpass')).count()
        if ccount > 0:
            if request.POST.get('txtnewpass') == request.POST.get('txtconpass'):
                stationdata = ServiceStation.objects.get(id=request.session["sid"], servicestation_password=request.POST.get('txtcurpass'))
                stationdata.servicestation_password = request.POST.get('txtnewpass')
                stationdata.save()
                return render(request, "ServiceStation/ChangePassword.html", {'msg': "Password Updated"})
            else:
                return render(request, "ServiceStation/ChangePassword.html", {'msg1': "Error in confirm Password"})
        else:
            return render(request, "ServiceStation/ChangePassword.html", {'msg1': "Error in current password"})
    return render(request, "ServiceStation/ChangePassword.html")



def add_slot(request):
    types = Type.objects.all()
    prodata = ServiceStation.objects.get(id=request.session["sid"])
    slots= Slot.objects.filter(slot_servicestation=prodata)

    if request.method == "POST":
        slot_type = Type.objects.get(id=request.POST.get('sel_type'))
        slot_price = request.POST.get('txtprice')
        Slot.objects.create(slot_type=slot_type,slot_price=slot_price,slot_servicestation=prodata)
        return redirect("ServiceStation:add_slot")
    return render(request, "ServiceStation/AddSlot.html", {'slots': slots,"types":types})



def delete_slot(request, sid):
    Slot.objects.get(id=sid).delete()
    return redirect("ServiceStation:add_slot")
