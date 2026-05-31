from django.shortcuts import render, redirect, get_object_or_404
from hostel.models import Hostel, Block, Floor
from hostel.forms import HostelForm, BlockForm, FloorForm
from django.contrib.auth.decorators import login_required
from .decorators import admin_required

# =====================================================
# HOSTEL VIEWS
# =====================================================
@login_required
@admin_required
def hostel_list(request):
    hostels = Hostel.objects.all()
    search = request.GET.get("search")
    if search:
        hostels = hostels.filter(name__icontains=search)
    context = {"hostels": hostels}
    return render(request,"hostel/hostel_list.html",context)

@login_required
@admin_required
def hostel_detail(request, pk):
    hostel = get_object_or_404(Hostel, pk=pk)
    blocks = hostel.blocks.all()
    context = {"hostel": hostel, "blocks": blocks}
    return render(request,"hostel/hostel_detail.html",context)

@login_required
@admin_required
def hostel_create(request):
    if request.method == "POST":
        form = HostelForm(request.POST,request.FILES)
        if form.is_valid():
            form.save()
            return redirect("hostel_list")
    else:
        form = HostelForm()
    context = {"form": form}
    return render(request,"hostel/hostel_form.html",context)

@login_required
@admin_required
def hostel_update(request, pk):
    hostel = get_object_or_404(Hostel,pk=pk)
    if request.method == "POST":
        form = HostelForm(request.POST,request.FILES,instance=hostel)
        if form.is_valid():
            form.save()
            return redirect("hostel_detail",pk=hostel.pk)
    else:
        form = HostelForm(instance=hostel)
    context = {"form": form,"object": hostel}
    return render(request,"hostel/hostel_form.html",context)

@login_required
@admin_required
def hostel_delete(request, pk):
    hostel = get_object_or_404(Hostel,pk=pk)
    if request.method == "POST":
        hostel.delete()
        return redirect("hostel_list")
    context = {"object": hostel}
    return render(request,"hostel/hostel_delete.html",context)

# =====================================================
# BLOCK VIEWS
# =====================================================
@login_required
@admin_required
def block_list(request):
    blocks = Block.objects.select_related("hostel")
    search = request.GET.get("search")
    hostel = request.GET.get("hostel")
    if search:
        blocks = blocks.filter(name__icontains=search)
    if hostel:
        blocks = blocks.filter(hostel_id=hostel)
    context = {"blocks": blocks, "hostels": Hostel.objects.all()}
    return render(request,"hostel/block_list.html",context)

@login_required
@admin_required
def block_create(request):
    if request.method == "POST":
        form = BlockForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("block_list")
    else:
        form = BlockForm()
    return render(request,"hostel/block_form.html",{"form": form})

@login_required
@admin_required
def block_update(request, pk):
    block = get_object_or_404(Block,pk=pk)
    if request.method == "POST":
        form = BlockForm(request.POST,instance=block)
        if form.is_valid():
            form.save()
            return redirect("block_list")
    else:
        form = BlockForm(instance=block)
    return render(request,"hostel/block_form.html",{"form": form,"object": block})

@login_required
@admin_required
def block_delete(request, pk):
    block = get_object_or_404(Block,pk=pk)
    if request.method == "POST":
        block.is_active = False
        block.save()
        return redirect("block_list")
    return render(request,"hostel/block_delete.html",{"object": block})

# =====================================================
# FLOOR VIEWS
# =====================================================
@login_required
@admin_required
def floor_list(request):
    floors = Floor.objects.select_related("block","block__hostel")
    search = request.GET.get("search")
    hostel = request.GET.get("hostel")
    block = request.GET.get("block")
    if search:
        floors = floors.filter(floor_number__icontains=search)
    if hostel:
        floors = floors.filter(block__hostel_id=hostel)
    if block:
        floors = floors.filter(block_id=block)
    context = {"floors": floors, "hostels": Hostel.objects.all(), "blocks": Block.objects.all()}
    return render(request,"hostel/floor_list.html",context)

@login_required
@admin_required
def floor_create(request):
    if request.method == "POST":
        form = FloorForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("floor_list")
    else:
        form = FloorForm()
    return render(request,"hostel/floor_form.html",{"form": form})

@login_required
@admin_required
def floor_update(request, pk):
    floor = get_object_or_404(Floor,pk=pk)
    if request.method == "POST":
        form = FloorForm(request.POST,instance=floor)
        if form.is_valid():
            form.save()
            return redirect("floor_list")
    else:
        form = FloorForm(instance=floor)
    return render(request,"hostel/floor_form.html",{"form": form,"object": floor})

@login_required
@admin_required
def floor_delete(request, pk):
    floor = get_object_or_404(Floor,pk=pk)
    if request.method == "POST":
        floor.is_active = False
        floor.save()
        return redirect("floor_list")
    return render(request,"hostel/floor_delete.html",{"object": floor})