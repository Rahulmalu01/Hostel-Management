from django.urls import path
from hostel import views

urlpatterns = [
    # HOSTELS
    path("",views.hostel_list,name="hostel_list"),
    path("create/",views.hostel_create,name="hostel_create"),
    path("<int:pk>/",views.hostel_detail,name="hostel_detail"),
    path("<int:pk>/edit/",views.hostel_update,name="hostel_update"),
    path("<int:pk>/delete/",views.hostel_delete,name="hostel_delete"),

    # BLOCKS
    path("blocks/",views.block_list,name="block_list"),
    path("blocks/create/",views.block_create,name="block_create"),
    path("blocks/<int:pk>/edit/",views.block_update,name="block_update"),
    path("blocks/<int:pk>/delete/",views.block_delete,name="block_delete"),

    # FLOORS
    path("floors/",views.floor_list,name="floor_list"),
    path("floors/create/",views.floor_create,name="floor_create"),
    path("floors/<int:pk>/edit/",views.floor_update,name="floor_update"),
    path("floors/<int:pk>/delete/",views.floor_delete,name="floor_delete"),
]