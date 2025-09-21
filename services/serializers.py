from rest_framework import serializers
from .models import ServiceType, ServiceRequest, Quote, Booking

# Serializer pour les types de service
class ServiceTypeSerializer(serializers.ModelSerializer):
    class Meta:
        model = ServiceType
        fields = '__all__'

# Serializer pour les demandes de service
class ServiceRequestSerializer(serializers.ModelSerializer):
    class Meta:
        model = ServiceRequest
        fields = '__all__'

# Serializer pour les devis
class QuoteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Quote
        fields = '__all__'

# Serializer pour les réservations / bookings
class BookingSerializer(serializers.ModelSerializer):
    class Meta:
        model = Booking
        fields = '__all__'
