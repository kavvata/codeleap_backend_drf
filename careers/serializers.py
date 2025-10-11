from rest_framework import routers, serializers, viewsets
from careers.models import CareerPost


class CareerPostSerializer(serializers.ModelSerializer[CareerPost]):
    class Meta:
        model = CareerPost
        fields = "__all__"


class CareerPostPatchSerializer(serializers.ModelSerializer[CareerPost]):
    class Meta:
        model = CareerPost
        fields = ["title", "content"]
