# from django.shortcuts import render, redirect, get_object_or_404
# from django.core.paginator import Paginator
# from .models import Destination, DestinationImage
# from .forms import DestinationForm
#
# # DRF
# from rest_framework import viewsets
# from .serializers import DestinationSerializer
#
#
# class DestinationViewSet(viewsets.ModelViewSet):
#     queryset = Destination.objects.all().order_by("-created_at")
#     serializer_class = DestinationSerializer
#
#
# # ------------------ Web Views ------------------
#
#
# def destination_list(request):
#     query = request.GET.get("q")
#     destinations = Destination.objects.all()
#     if query:
#         destinations = destinations.filter(place_name__icontains=query)
#
#     paginator = Paginator(destinations, 6)  # 6 destinations per page
#     page = request.GET.get("page")
#     destinations = paginator.get_page(page)
#
#     return render(request, "destination_list.html", {"destinations": destinations})
#
#
# def destination_detail(request, pk):
#     destination = get_object_or_404(Destination, pk=pk)
#     return render(request, "destination_detail.html", {"destination": destination})
#
#
# def create_destination(request):
#     if request.method == "POST":
#         form = DestinationForm(request.POST, request.FILES)
#         files = request.FILES.getlist("images")  # handled from template input name="images"
#         if form.is_valid():
#             dest = form.save()
#             for f in files:
#                 DestinationImage.objects.create(destination=dest, image=f)
#             return redirect("destination_list")
#     else:
#         form = DestinationForm()
#     return render(request, "create_destination.html", {"form": form})
#
#
# def add_images(request, pk):
#     """
#     Add more images to an existing destination (linked from homepage cards).
#     """
#     destination = get_object_or_404(Destination, pk=pk)
#     if request.method == "POST":
#         files = request.FILES.getlist("images")
#         for f in files:
#             DestinationImage.objects.create(destination=destination, image=f)
#         return redirect("destination_detail", pk=pk)
#
#     return render(request, "add_images.html", {"destination": destination})
#
#
# def edit_destination(request, pk):
#     destination = get_object_or_404(Destination, pk=pk)
#     if request.method == "POST":
#         form = DestinationForm(request.POST, request.FILES, instance=destination)
#         files = request.FILES.getlist("images")
#         if form.is_valid():
#             dest = form.save()
#             for f in files:
#                 DestinationImage.objects.create(destination=dest, image=f)
#             return redirect("destination_detail", pk=dest.pk)
#     else:
#         form = DestinationForm(instance=destination)
#     return render(request, "edit_destination.html", {"form": form, "destination": destination})
#
#
# def delete_destination(request, pk):
#     destination = get_object_or_404(Destination, pk=pk)
#     if request.method == "POST":
#         destination.delete()
#         return redirect("destination_list")
#     return render(request, "delete_destination.html", {"destination": destination})
#
#
# def search_destination(request):
#     query = request.GET.get('q')
#     if query:
#         try:
#             destination = Destination.objects.get(place_name__icontains=query)
#             return redirect('destination_detail', pk=destination.pk)
#         except Destination.DoesNotExist:
#             return render(request, 'search_results.html', {'query': query, 'not_found': True})
#     return redirect('destination_list')

from django.shortcuts import render, get_object_or_404, redirect
from django.http import HttpResponse
from django.forms import modelformset_factory
from .models import Destination, DestinationImage
from .forms import DestinationForm, DestinationImageForm
from rest_framework import viewsets
from .serializers import DestinationSerializer


# List all destinations
def destination_list(request):
    destinations = Destination.objects.all()
    return render(request, "destination_list.html", {"destinations": destinations})


# Destination detail
def destination_detail(request, pk):
    destination = get_object_or_404(Destination, pk=pk)
    return render(request, 'destination_detail.html', {'destination': destination})


# Create destination


def create_destination(request):
    if request.method == 'POST':
        form = DestinationForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('destination_list')  # 👈 Redirect after success
    else:
        form = DestinationForm()
    return render(request, 'create_destination.html', {'form': form})


# Edit destination
def edit_destination(request, pk):
    destination = get_object_or_404(Destination, pk=pk)
    if request.method == "POST":
        form = DestinationForm(request.POST, instance=destination)
        if form.is_valid():
            form.save()
            return redirect("destination_detail", pk=destination.pk)
    else:
        form = DestinationForm(instance=destination)
    return render(request, "edit_destination.html", {"form": form})


# Delete destination
def delete_destination(request, pk):
    destination = get_object_or_404(Destination, pk=pk)
    if request.method == "POST":
        destination.delete()
        return redirect("destination_list")
    return render(request, "delete_destination.html", {"destination": destination})


# Add extra images
def add_images(request, pk):
    destination = get_object_or_404(Destination, pk=pk)
    if request.method == 'POST':
        images = request.FILES.getlist('images')
        for img in images:
            DestinationImage.objects.create(destination=destination, image=img)
        return redirect('destination_detail', pk=destination.pk)
    return render(request, 'add_images.html', {'destination': destination})


# Search destination
def search_destination(request):
    query = request.GET.get("q")  # from the search bar
    results = []

    if query:
        results = Destination.objects.filter(place_name__icontains=query)  # case-insensitive search

        # if exactly one destination matches → show details page
        if results.count() == 1:
            return render(request, "destination_detail.html", {"destination": results.first()})

    return render(request, "search_results.html", {"results": results, "query": query})


class DestinationViewSet(viewsets.ModelViewSet):
    queryset = Destination.objects.all()
    serializer_class = DestinationSerializer
