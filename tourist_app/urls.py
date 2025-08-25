from django.urls import path, include
from rest_framework import routers
from . import views
from .views import DestinationViewSet

router = routers.DefaultRouter()
router.register(r"destinations", views.DestinationViewSet)

urlpatterns = [
    # Web
    path("", views.destination_list, name="destination_list"),  # root/homepage
    path('destination/<int:pk>/', views.destination_detail, name='destination_detail'),
    path('destination/create/', views.create_destination, name='create_destination'),
    path("destination/<int:pk>/edit/", views.edit_destination, name="edit_destination"),
    path("destination/<int:pk>/delete/", views.delete_destination, name="delete_destination"),
    path('destination/<int:pk>/add_images/', views.add_images, name='add_images'),
    path('search/', views.search_destination, name='search_destination'),

    # API
    path("api/", include(router.urls)),
]

