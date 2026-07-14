from django.urls import path
from . import views
from .views import (

    DocumentListCreateView,DocumentDeleteView
)

urlpatterns = [
   # path("", views.home, name="home"),
    path("",DocumentListCreateView.as_view(),name="document-list-create",),
    path(
        "<int:pk>/",
        DocumentDeleteView.as_view(),
        name="document-delete",
    ),
]