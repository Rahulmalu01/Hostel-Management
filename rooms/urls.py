from django.urls import path
from rooms import views

urlpatterns = [
    # ==========================
    # ROOMS
    # ==========================
    path("",views.room_list,name="room_list"),
    path("create/",views.room_create,name="room_create"),
    path("<int:pk>/",views.room_detail,name="room_detail"),
    path("<int:pk>/edit/",views.room_update,name="room_update"),
    path("<int:pk>/delete/",views.room_delete,name="room_delete"),

    # ==========================
    # BEDS
    # ==========================
    path("beds/",views.bed_list,name="bed_list"),
    path("beds/create/",views.bed_create,name="bed_create"),
    path("beds/<int:pk>/edit/",views.bed_update,name="bed_update"),
    path("beds/<int:pk>/delete/",views.bed_delete,name="bed_delete"),
]