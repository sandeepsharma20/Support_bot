from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse

def home(request):
    return HttpResponse("Hello")

from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from .models import Document
from .serializers import DocumentSerializers
class DocumentListCreateView(generics.ListCreateAPIView):
    serializer_class=DocumentSerializers
    permission_classes=[IsAuthenticated]
    def get_queryset(self):
        return Document.objects.filter(
            uploaded_by=self.request_user
        )
    def perform_create(self, serializer):
        serializer.save(
            uploaded_by=self.request.user
        )

class DocumentDeleteView(generics.DestroyAPIView):
    serializer_class=DocumentSerializers
    permission_classes=[IsAuthenticated]
     
    def get_queryset(self):
        return Document.objects.filter(
            uploaded_by=self.request.user
        ) 