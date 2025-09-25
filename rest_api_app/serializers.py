from rest_framework import serializers
from .models import*

class SampleProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = SampleProductTable
        fields = "__all__"