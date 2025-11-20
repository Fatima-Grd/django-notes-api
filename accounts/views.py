from django.shortcuts import render
from rest_framework import generics, status, permissions
from rest_framework.decorators import permission_classes
from rest_framework.response import Response
from django.contrib.auth.models import User
from .serializers import UserSerializer


class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [permissions.AllowAny]

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)

        if serializer.is_valid():
            self.perform_create(serializer)
            return Response(
                {
                    "message": "User has been created successfully",
                    "user_id": serializer.data['id'],
                    "username": serializer.data['username']
                },
                status=status.HTTP_201_CREATED
            )
        else:
            return Response(
                {
                    "message": "Error",
                    "details": serializer.errors
                },
                status=status.HTTP_400_BAD_REQUEST
            )

    #def perform_create(self, serializer):
       # serializer.save()

