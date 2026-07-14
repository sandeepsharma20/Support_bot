from rest_framework import serializers
from .models import Document

class DocumentSerializers(serializers.ModelSerializer):
    uploaded_by=serializers.ReadOnlyField(source="uploaded_by.username")
    class Meta:
        model=Document
        fields=[
            "id",
            "title",
            "file",
            "uploaded_by",
            "uploaded_at",
        ]
        read_only_fields=[
            "uploaded_by",
            'uploaded_at',
        ]
