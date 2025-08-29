from rest_framework import serializers
from .models import Mapping
from patients.models import Patient
from doctors.models import Doctor

class MappingSerializer(serializers.ModelSerializer):
    class Meta:
        model = Mapping
        fields = '__all__'

    def validate(self, data):
        patient_id = data['patient'].id
        doctor_id = data['doctor'].id

        if not Patient.objects.filter(id=patient_id).exists():
            raise serializers.ValidationError("Patient does not exist.")

        if not Doctor.objects.filter(id=doctor_id).exists():
            raise serializers.ValidationError("Doctor does not exist.")

        return data
