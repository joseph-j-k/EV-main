from django.shortcuts import render, redirect, get_object_or_404
from Admin.models import *
from Guest.models import *
from django.http import Http404

# Homepage View
def Homepage(request):
    return render(request, 'Admin/Homepage.html')

# AdminPage View (List and Create)
def AdminPage(request):
    admin = Admin.objects.all()
    if request.method == "POST":
        admin_name = request.POST.get('txtname')
        admin_email = request.POST.get('txtemail')
        admin_password = request.POST.get('txtpassword')
        Admin.objects.create(
            admin_name=admin_name,
            admin_email=admin_email,
            admin_password=admin_password
        )
        return redirect("Admin:AdminPage")
    else:
        return render(request, "Admin/AdminPage.html", {'admin': admin})

# Delete Admin View
def deleteAdmin(request, did):
    Admin.objects.get(id=did).delete()
    return redirect("Admin:AdminPage")

# Update Admin View
def updateAdmin(request, eid):
    editdata = Admin.objects.get(id=eid)
    if request.method == "POST":
        editdata.admin_name = request.POST.get("txtname")
        editdata.admin_email = request.POST.get("txtemail")
        editdata.admin_password = request.POST.get("txtpassword")
        editdata.save()
        return redirect("Admin:AdminPage")
    else:
        return render(request, "Admin/AdminPage.html", {"editdata": editdata})
    


# Brand Views
def BrandPage(request):
    brands = Brand.objects.all()
    if request.method == "POST":
        brand_name = request.POST.get('txtbrandname')
        Brand.objects.create(brand_name=brand_name)
        return redirect("Admin:BrandPage")
    return render(request, "Admin/BrandPage.html", {'brands': brands})

def deleteBrand(request, bid):
    Brand.objects.get(id=bid).delete()
    return redirect("Admin:BrandPage")

def updateBrand(request, bid):
    brand = get_object_or_404(Brand, id=bid)
    if request.method == "POST":
        brand.brand_name = request.POST.get("txtbrandname")
        brand.save()
        return redirect("Admin:BrandPage")
    return render(request, "Admin/BrandPage.html", {"brand": brand})

# Type Views
def TypePage(request):
    types = Type.objects.all()
    if request.method == "POST":
        type_name = request.POST.get('txttypename')
        Type.objects.create(type_name=type_name)
        return redirect("Admin:TypePage")
    return render(request, "Admin/TypePage.html", {'types': types})

def deleteType(request, tid):
    Type.objects.get(id=tid).delete()
    return redirect("Admin:TypePage")

def updateType(request, tid):
    type_obj = get_object_or_404(Type, id=tid)
    if request.method == "POST":
        type_obj.type_name = request.POST.get("txttypename")
        type_obj.save()
        return redirect("Admin:TypePage")
    return render(request, "Admin/TypePage.html", {"type": type_obj})


# List pending charging stations
def ChargingStationVerification(request):
    ChargingStationData = PowerStation.objects.filter(powerstation_status=0)
    return render(request, "Admin/ChargingStationVerification.html", {"ChargingStationData": ChargingStationData})



# List Accepted charging stations
def ChargingStationAccepted(request):
    ChargingStationData = PowerStation.objects.filter(powerstation_status=1)
    return render(request, "Admin/ChargingStationVerification.html", {"ChargingStationData": ChargingStationData})



# List Rejected charging stations
def ChargingStationRejected(request):
    ChargingStationData = PowerStation.objects.filter(powerstation_status=2)
    return render(request, "Admin/ChargingStationVerification.html", {"ChargingStationData": ChargingStationData})

# Accept a charging station
def acceptChargingStation(request, station_id):
    try:
        station = PowerStation.objects.get(id=station_id)
        station.powerstation_status = 1  # Accepted
        station.save()
    except PowerStation.DoesNotExist:
        raise Http404("Charging station does not exist")
    return redirect("Admin:ChargingStationVerification")  # Adjust URL name as needed

# Reject a charging station
def rejectChargingStation(request, station_id):
    try:
        station = PowerStation.objects.get(id=station_id)
        station.powerstation_status = 2  # Rejected
        station.save()
    except PowerStation.DoesNotExist:
        raise Http404("Charging station does not exist")
    return redirect("Admin:ChargingStationVerification")






# List pending charging stations
def ServiceStationVerification(request):
    ServiceStationData = ServiceStation.objects.filter(servicestation_status=0)
    return render(request, "Admin/ServiceStationVerification.html", {"ServiceStationData": ServiceStationData})



# List Accepted charging stations
def ServiceStationAccepted(request):
    ServiceStationData = ServiceStation.objects.filter(servicestation_status=1)
    return render(request, "Admin/ServiceStationVerification.html", {"ServiceStationData": ServiceStationData})



# List Rejected charging stations
def ServiceStationRejected(request):
    ServiceStationData = ServiceStation.objects.filter(servicestation_status=2)
    return render(request, "Admin/ServiceStationVerification.html", {"ServiceStationData": ServiceStationData})

# Accept a charging station
def acceptServiceStation(request, station_id):
    try:
        station = ServiceStation.objects.get(id=station_id)
        station.servicestation_status = 1  # Accepted
        station.save()
    except ServiceStation.DoesNotExist:
        raise Http404("Charging station does not exist")
    return redirect("Admin:ServiceStationVerification")  # Adjust URL name as needed

# Reject a charging station
def rejectServiceStation(request, station_id):
    try:
        station = ServiceStation.objects.get(id=station_id)
        station.servicestation_status = 2  # Rejected
        station.save()
    except ServiceStation.DoesNotExist:
        raise Http404("Charging station does not exist")
    return redirect("Admin:ServiceStationVerification")







# List pending charging stations
def ServiceStationVerification(request):
    ServiceStationData = ServiceStation.objects.filter(servicestation_status=0)
    return render(request, "Admin/ServiceStationVerification.html", {"ServiceStationData": ServiceStationData})



# List Accepted charging stations
def ServiceStationAccepted(request):
    ServiceStationData = ServiceStation.objects.filter(servicestation_status=1)
    return render(request, "Admin/ServiceStationVerification.html", {"ServiceStationData": ServiceStationData})



# List Rejected charging stations
def ServiceStationReject(request):
    ServiceStationData = ServiceStation.objects.filter(servicestation_status=2)
    return render(request, "Admin/ServiceStationVerification.html", {"ServiceStationData": ServiceStationData})

# Accept a charging station
def acceptServiceStation(request, station_id):
    try:
        station = ServiceStation.objects.get(id=station_id)
        station.servicestation_status = 1  # Accepted
        station.save()
    except ServiceStation.DoesNotExist:
        raise Http404("Charging station does not exist")
    return redirect("Admin:ServiceStationVerification")  # Adjust URL name as needed

# Reject a charging station
def rejectServiceStation(request, station_id):
    try:
        station = ServiceStation.objects.get(id=station_id)
        station.servicestation_status = 2  # Rejected
        station.save()
    except ServiceStation.DoesNotExist:
        raise Http404("Charging station does not exist")
    return redirect("Admin:ServiceStationVerification")





# List pending parking stations
def ParkingStationVerification(request):
    ParkingStationData = ParkingStation.objects.filter(parkingstation_status=0)
    return render(request, "Admin/ParkingStationVerification.html", {"ParkingStationData": ParkingStationData})

# List accepted parking stations
def ParkingStationAccepted(request):
    ParkingStationData = ParkingStation.objects.filter(parkingstation_status=1)
    return render(request, "Admin/ParkingStationAccepted.html", {"ParkingStationData": ParkingStationData})

# List rejected parking stations
def ParkingStationRejected(request):
    ParkingStationData = ParkingStation.objects.filter(parkingstation_status=2)
    return render(request, "Admin/ParkingStationRejected.html", {"ParkingStationData": ParkingStationData})

# Accept a parking station
def acceptParkingStation(request, station_id):
    try:
        station = ParkingStation.objects.get(id=station_id)
        station.parkingstation_status = 1  # Accepted
        station.save()
    except ParkingStation.DoesNotExist:
        raise Http404("Parking station does not exist")
    return redirect("Admin:ParkingStationVerification")  # Adjust URL name as needed

# Reject a parking station
def rejectParkingStation(request, station_id):
    try:
        station = ParkingStation.objects.get(id=station_id)
        station.parkingstation_status = 2  # Rejected
        station.save()
    except ParkingStation.DoesNotExist:
        raise Http404("Parking station does not exist")
    return redirect("Admin:ParkingStationVerification")