from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404

from app.settings.models import Settings
from app.settings.serializers import SettingsSerializer


class PublicSettingsListAPIView(APIView):

    def get(self, request):

        settings = Settings.objects.filter(
            is_public=True
        ).order_by("key")

        serializer = SettingsSerializer(settings, many=True)

        return Response(serializer.data)


class PublicSettingsDetailAPIView(APIView):

    def get(self, request, key):

        setting = get_object_or_404(
            Settings,
            key=key,
            is_public=True
        )

        serializer = SettingsSerializer(setting)

        return Response(serializer.data)


class AdminSettingsListCreateAPIView(APIView):


    def get(self, request):

        settings = Settings.objects.all()

        serializer = SettingsSerializer(settings, many=True)

        return Response(serializer.data)

    def post(self, request):

        serializer = SettingsSerializer(data=request.data)

        if serializer.is_valid():

            serializer.save()

            return Response(
                serializer.data,
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )


class AdminSettingsDetailAPIView(APIView):


    def get_object(self, pk):
        return get_object_or_404(Settings, pk=pk)

    def get(self, request, pk):

        setting = self.get_object(pk)

        serializer = SettingsSerializer(setting)

        return Response(serializer.data)

    def put(self, request, pk):

        setting = self.get_object(pk)

        serializer = SettingsSerializer(setting, data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(serializer.errors)

    def patch(self, request, pk):

        setting = self.get_object(pk)

        serializer = SettingsSerializer(
            setting,
            data=request.data,
            partial=True
        )

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(serializer.errors)

    def delete(self, request, pk):

        setting = self.get_object(pk)

        setting.delete()

        return Response(status=status.HTTP_204_NO_CONTENT)