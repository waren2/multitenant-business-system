from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect
from .models import Vehicle, Journey
from django.contrib.auth.decorators import login_required

@login_required
def dashboard(request):
    business = request.user.business
    if request.method == "POST":
        reg = request.POST.get("reg")
        driver = request.POST.get("driver")
        phone = request.POST.get("phone")
        Vehicle.objects.create(business=business, reg_number=reg, driver_name=driver, driver_phone=phone)
        return redirect("logistics:dashboard")
    vehicles = Vehicle.objects.filter(business=business)
    journeys = Journey.objects.filter(business=business)
    total_freight = sum([j.freight_amount for j in journeys])
    total_fuel = sum([j.fuel_cost for j in journeys])
    net = total_freight - total_fuel
    return render(request, "logistics/dashboard.html", {"vehicles": vehicles, "journeys": journeys, "total_freight": total_freight, "total_fuel": total_fuel, "net": net})



def logistics_dashboard(request):
    vehicles = Vehicle.objects.all()
    total_freight = sum(j.freight_amount for j in Journey.objects.all())
    total_fuel = sum(j.fuel for j in Journey.objects.all())
    net_profit = total_freight - total_fuel
    
    # annotate vehicle totals
    vehicle_data = []
    for v in vehicles:
        freight = sum(j.freight_amount for j in v.journey_set.all())
        fuel = sum(j.fuel for j in v.journey_set.all())
        profit = freight - fuel
        v.total_freight = freight
        v.total_fuel = fuel
        v.net_profit = profit
        vehicle_data.append(v)

    return render(request, "logistics/logistics_dashboard.html", {
        "vehicles": vehicle_data,
        "total_freight": total_freight,
        "total_fuel": total_fuel,
        "net_profit": net_profit,
        "currency": "KES"  # or USD depending on your system
    })
