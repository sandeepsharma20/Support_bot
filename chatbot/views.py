from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated

from .serializers import ChatSerializer
from documents.rag import ask_question


class ChatAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        serializer = ChatSerializer(data=request.data)

        if serializer.is_valid():
            question = serializer.validated_data["question"]

            answer = ask_question(question)

            return Response({
                "question": question,
                "answer": answer
            })

        return Response(serializer.errors, status=400)