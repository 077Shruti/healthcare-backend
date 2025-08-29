from rest_framework import generics, permissions, status
from rest_framework.response import Response
from .models import Mapping
from .serializers import MappingSerializer

class MappingListCreateView(generics.ListCreateAPIView):
    queryset = Mapping.objects.all()
    serializer_class = MappingSerializer
    permission_classes = [permissions.IsAuthenticated]

from rest_framework.views import APIView

class PatientMappingsView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request, patient_id):
        mappings = Mapping.objects.filter(patient_id=patient_id)
        serializer = MappingSerializer(mappings, many=True)
        return Response(serializer.data)

# Delete a mapping
class MappingDeleteView(generics.DestroyAPIView):
    queryset = Mapping.objects.all()
    serializer_class = MappingSerializer
    permission_classes = [permissions.IsAuthenticated]
