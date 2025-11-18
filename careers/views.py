from typing import Optional

from rest_framework import status
from rest_framework.generics import get_object_or_404
from rest_framework.request import Request
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework import viewsets as vs

from careers.models import CareerPost
from careers.serializers import CareerPostPatchSerializer, CareerPostSerializer


# Create your views here.
class CareerPostView(APIView):
    def post(self, request: Request):
        serializer = CareerPostSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def get(self, request: Request, id: Optional[int] = None):
        if id is not None:
            post = get_object_or_404(CareerPost, pk=id)
            serializer = CareerPostSerializer(post)

            return Response(serializer.data, status.HTTP_200_OK)

        posts = CareerPost.objects.all()
        serializer = CareerPostSerializer(posts, many=True)

        return Response(serializer.data, status.HTTP_200_OK)

    def patch(self, request: Request, id: int):
        post = get_object_or_404(CareerPost, pk=id)

        update_serializer = CareerPostPatchSerializer(data=request.data)

        if update_serializer.is_valid():
            update_data = update_serializer.data
            post.title = update_data.get("title")
            post.content = update_data.get("content")
            post.save()
            post.refresh_from_db()

            serializer = CareerPostSerializer(post)
            return Response(serializer.data, status.HTTP_200_OK)

        return Response({}, status.HTTP_400_BAD_REQUEST)

    def delete(self, request: Request, id: int):
        post = get_object_or_404(CareerPost, pk=id)
        post.delete()

        return Response(None, status.HTTP_204_NO_CONTENT)


class CareerPostViewset(vs.ModelViewSet):
    queryset = CareerPost.objects.all()
    serializer_class = CareerPostSerializer
