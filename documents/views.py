from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse

def home(request):
    return HttpResponse("Hello")

from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from .models import Document
from .serializers import DocumentSerializers
from rest_framework.views import APIView
from rest_framework.response import Response


from .chatbot import ask_question

class DocumentListCreateView(generics.ListCreateAPIView):
    queryset = Document.objects.all()   # Add this line
    serializer_class = DocumentSerializers
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Document.objects.filter(
            uploaded_by=self.request.user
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
    
class ChatbotView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        question = request.data.get("question")

        if not question:
            return Response(
                {"error": "Question is required."},
                status=400
            )

        answer = ask_question(question)

        return Response({
            "question": question,
            "answer": answer
        })    

