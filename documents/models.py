from django.db import models

# Create your models here.
from django.contrib.auth import get_user_model
User=get_user_model()
class Document(models.Model):
    title=models.CharField(max_length=255)
    file=models.FileField(upload_to="documents/")
    
    uploaded_by=models.ForeignKey(User, on_delete=models.CASCADE,
    related_name="documents"                                     )
    uploaded_at=models.DateField(auto_now_add=True)
    def __str__(self):
        return self.title;