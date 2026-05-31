from django.shortcuts import render,redirect,get_object_or_404
from django.contrib import messages
from rooms.models import Room,Bed
from rooms.forms import RoomForm,BedForm
from rooms.decorators import room_management_required

# =====================================================
# ROOMS
# =====================================================
@room_management_required
def room_list(request):
    rooms = Room.objects.select_related("floor","floor__block","floor__block__hostel")
    search = request.GET.get("search")
    if search:
        rooms = rooms.filter(room_number__icontains=search)
    occupied_beds = Bed.objects.filter(is_occupied=True,is_active=True).count()
    available_beds = Bed.objects.filter(is_occupied=False,is_active=True).count()
    context = {"rooms": rooms,"occupied_beds": occupied_beds,"available_beds": available_beds,}
    return render(request,"rooms/room_list.html",context)

@room_management_required
def room_detail(request, pk):
    room = get_object_or_404(Room.objects.select_related("floor","floor__block","floor__block__hostel"),pk=pk)
    beds = room.beds.filter(is_active=True)
    context = {"room": room,"beds": beds,}
    return render(request,"rooms/room_detail.html",context)

@room_management_required
def room_create(request):
    if request.method == "POST":
        form = RoomForm(request.POST)
        if form.is_valid():
            room = form.save()
            messages.success(request,f"Room {room.room_number} created successfully.")
            return redirect("room_detail",room.pk)
    else:
        form = RoomForm()
    return render(request,"rooms/room_form.html",{"form": form})

@room_management_required
def room_update(request, pk):
    room = get_object_or_404(Room,pk=pk)
    if request.method == "POST":
        form = RoomForm(request.POST,instance=room)
        if form.is_valid():
            form.save()
            messages.success(request,"Room updated successfully.")
            return redirect("room_detail",room.pk)
    else:
        form = RoomForm(instance=room)
    return render(request,"rooms/room_form.html",{"form": form,"object": room})

@room_management_required
def room_delete(request, pk):
    room = get_object_or_404(Room,pk=pk)
    if request.method == "POST":
        room.is_active = False
        room.save()
        messages.success(request,"Room deactivated successfully.")
        return redirect("room_list")
    return render(request,"rooms/room_delete.html",{"object": room})

# =====================================================
# BEDS
# =====================================================
@room_management_required
def bed_list(request):
    beds = Bed.objects.select_related("room","room__floor","room__floor__block","room__floor__block__hostel")
    search = request.GET.get("search")
    if search:
        beds = beds.filter(bed_number__icontains=search)
    occupied_beds = beds.filter(is_occupied=True).count()
    available_beds = beds.filter(is_occupied=False).count()
    total_beds = beds.count()
    occupancy_rate = 0
    if total_beds > 0:
        occupancy_rate = round((occupied_beds / total_beds) * 100, 1)
    context = {"beds": beds,"occupied_beds": occupied_beds,"available_beds":available_beds,"occupancy_rate":occupancy_rate,}
    return render(request,"rooms/bed_list.html",context)

@room_management_required
def bed_create(request):
    if request.method == "POST":
        form = BedForm(request.POST)
        if form.is_valid():
            bed = form.save()
            messages.success(request,f"Bed {bed.bed_number} created successfully.")
            return redirect("bed_list")
    else:
        form = BedForm()
    return render(request,"rooms/bed_form.html",{"form": form})

@room_management_required
def bed_update(request, pk):
    bed = get_object_or_404(Bed,pk=pk)
    if request.method == "POST":
        form = BedForm(request.POST,instance=bed)
        if form.is_valid():
            form.save()
            messages.success(request,"Bed updated successfully.")
            return redirect("bed_list")
    else:
        form = BedForm(instance=bed)
    return render(request,"rooms/bed_form.html",{"form": form,"object": bed})

@room_management_required
def bed_delete(request, pk):
    bed = get_object_or_404(Bed,pk=pk)
    if request.method == "POST":
        bed.is_active = False
        bed.save()
        messages.success(request,"Bed deactivated successfully.")
        return redirect("bed_list")
    return render(request,"rooms/bed_delete.html",{"object": bed})