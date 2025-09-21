from rest_framework import viewsets
from django.shortcuts import render
from .models import ServiceType, ServiceRequest, Quote, Booking
from .serializers import (
    ServiceTypeSerializer,
    ServiceRequestSerializer,
    QuoteSerializer,
    BookingSerializer
)

# ViewSet pour les types de service
class ServiceTypeViewSet(viewsets.ModelViewSet):
    queryset = ServiceType.objects.all()
    serializer_class = ServiceTypeSerializer

# ViewSet pour les demandes de service
class ServiceRequestViewSet(viewsets.ModelViewSet):
    queryset = ServiceRequest.objects.all()
    serializer_class = ServiceRequestSerializer

# ViewSet pour les devis
class QuoteViewSet(viewsets.ModelViewSet):
    queryset = Quote.objects.all()
    serializer_class = QuoteSerializer

# ViewSet pour les réservations
class BookingViewSet(viewsets.ModelViewSet):
    queryset = Booking.objects.all()
    serializer_class = BookingSerializer

    
def search(request):
    query = request.GET.get('q', '')
    results = ServiceType.objects.filter(name__icontains=query) if query else []
    return render(request, "services/search_results.html", {"query": query, "results": results})