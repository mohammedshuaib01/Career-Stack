from django.shortcuts import render
from .serializers import JobSerializer
from rest_framework import generics
from .models import Job
from rest_framework.permissions import IsAuthenticated


class JobListCreateView(generics.ListCreateAPIView):
    queryset = Job.objects.all()
    serializer_class = JobSerializer
    permission_classes = [IsAuthenticated]


    def perform_create(self, serializer):
        serializer.save(created_by= self.request.user)


class JobDetailVew(generics.RetrieveAPIView):
    queryset = Job.objects.all()
    serializer_class = JobSerializer



