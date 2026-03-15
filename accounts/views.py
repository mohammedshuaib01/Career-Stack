from django.shortcuts import render
from rest_framework import generics
from django.contrib.auth.models import User
from .serializers import RegistrationSerializer
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated


# Create your views here.

class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = RegistrationSerializer


class ProfileView(APIView):
    authentication_classes = [IsAuthenticated]

    def get(self, request):
        user = request.User
        data = {
            "username":  user.username,
            "email": user.email
         }
        
        return Response(data)