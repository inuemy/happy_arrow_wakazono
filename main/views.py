from django.shortcuts import render
from .models import Gallery

def index(request):
    return render(request, "main/index.html")

def gallery(request):
    galleries = Gallery.objects.order_by("-created_at")
    return render(request, "main/gallery_page.html", {
        "galleries": galleries
    })