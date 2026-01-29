from django.shortcuts import render,redirect
from .models import *
from django.contrib import messages

# Create your views here.
def Homepage(request):
    return render(request, 'Guest/Homepage.html')

def ChargingStationDef(request):
    if request.method == "POST":
        name = request.POST.get('name')
        email = request.POST.get('email')
        address = request.POST.get('txtaddress')
        photo = request.FILES.get('txtphoto')
        proof = request.FILES.get('txtproof')
        password = request.POST.get('password')
        
        # Assuming latitude and longitude are required fields, you might need to add them to your form
        # For this example, I'll set default values of 0.0 if not provided
        latitude = request.POST.get('latitude', '0.0')
        longitude = request.POST.get('longitude', '0.0')
        
        PowerStation.objects.create(
            powerstation_name=name,
            powerstation_email=email,
            powerstation_password=password,
            powerstation_address=address,
            powerstation_photo=photo,
            powerstation_proof=proof,
            powerstation_lat=latitude,
            powerstation_log=longitude,
        )
        return redirect('Guest:Login')  # Assuming a success page exists
    else:
        return render(request, 'Guest/ChargingStation.html')
    

def ServiceStationDef(request):
    if request.method == "POST":
        name = request.POST.get('name')
        email = request.POST.get('email')
        address = request.POST.get('txtaddress')
        photo = request.FILES.get('txtphoto')
        proof = request.FILES.get('txtproof')
        password = request.POST.get('password')
        
        # Assuming latitude and longitude are required fields, you might need to add them to your form
        # For this example, I'll set default values of 0.0 if not provided
        latitude = request.POST.get('latitude', '0.0')
        longitude = request.POST.get('longitude', '0.0')
        
        ServiceStation.objects.create(
            servicestation_name=name,
            servicestation_email=email,
            servicestation_password=password,
            servicestation_address=address,
            servicestation_photo=photo,
            servicestation_proof=proof,
            servicestation_lat=latitude,
            servicestation_log=longitude,
        )
        return redirect('Guest:Login')  # Assuming a success page exists
    else:
        return render(request, 'Guest/ServiceStation.html')
    





def ParkingStationDef(request):
    if request.method == "POST":
        name = request.POST.get('name')
        email = request.POST.get('email')
        address = request.POST.get('txtaddress')
        photo = request.FILES.get('txtphoto')
        proof = request.FILES.get('txtproof')
        password = request.POST.get('password')
        
        # Assuming latitude and longitude are required fields, you might need to add them to your form
        # For this example, I'll set default values of 0.0 if not provided
        latitude = request.POST.get('latitude', '0.0')
        longitude = request.POST.get('longitude', '0.0')
        
        ParkingStation.objects.create(
            parkingstation_name=name,
            parkingstation_email=email,
            parkingstation_password=password,
            parkingstation_address=address,
            parkingstation_photo=photo,
            parkingstation_proof=proof,
            parkingstation_lat=latitude,
            parkingstation_log=longitude,
        )
        return redirect('Guest:Login')  # Assuming a success page exists
    else:
        return render(request, 'Guest/ParkingStation.html')


def Registration(request):
    if request.method == "POST":
        # Process form data here
        name = request.POST.get('name')
        email = request.POST.get('email')
        password = request.POST.get('password')
        address = request.POST.get('address')
        
        User.objects.create(
            user_name=name,
            user_email=email,
            user_password=password,  # Should be hashed in production
            user_address=address
        )
        return redirect('Guest:Login')  # Assuming a success page exists
    return render(request, 'Guest/Registration.html')

def Login(request):
    if request.method == "POST":
        email = request.POST.get("email")
        password = request.POST.get("password")

        try:
            usercount = User.objects.filter(user_email=email, user_password=password).count()
            admincount = Admin.objects.filter(admin_email=email, admin_password=password).count()
            powercount = PowerStation.objects.filter(powerstation_email=email, powerstation_password=password).count()
            servicecount = ServiceStation.objects.filter(servicestation_email=email, servicestation_password=password).count()
            parkingcount = ParkingStation.objects.filter(parkingstation_email=email, parkingstation_password=password).count()


            if usercount > 0:
                user = User.objects.get(user_email=email, user_password=password)
                request.session["uid"] = user.id
                messages.success(request, "Login successful!")
                return redirect("User:Homepage")
            if admincount > 0:
                admin = Admin.objects.get(admin_email=email, admin_password=password)
                request.session["aid"] = admin.id
                messages.success(request, "Login successful!")
                return redirect("Admin:Homepage")
            elif powercount > 0:
                powerstation = PowerStation.objects.get(powerstation_email=email, powerstation_password=password)
                print(powerstation.powerstation_status)
                if  powerstation.powerstation_status == 0:
                    messages.warning(request, "Your verification is pending.")
                else:
                    request.session["pid"] = powerstation.id
                    messages.success(request, "Login successful!")
                    return redirect("PowerStation:Homepage")
            elif servicecount > 0:
                servicestation = ServiceStation.objects.get(servicestation_email=email, servicestation_password=password)
                print(servicestation.servicestation_status)
                if  servicestation.servicestation_status == 0:
                    messages.warning(request, "Your verification is pending.")
                else:
                    request.session["sid"] = servicestation.id
                    messages.success(request, "Login successful!")
                    return redirect("ServiceStation:Homepage")
            elif parkingcount > 0:
                parkingstation = ParkingStation.objects.get(parkingstation_email=email, parkingstation_password=password)
                if  parkingstation.parkingstation_status == 0:
                    messages.warning(request, "Your verification is pending.")
                else:
                    request.session["pkid"] = parkingstation.id
                    messages.success(request, "Login successful!")
                    return redirect("ParkingStation:Homepage")
            else:
                messages.error(request, "Invalid email or password.")
        except Exception as e:
            messages.error(request, f"Login failed: {str(e)}")
        return render(request, 'Guest/Login.html')
    return render(request, 'Guest/Login.html')

