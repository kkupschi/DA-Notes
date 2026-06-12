from django.contrib import admin
from django.urls import path, include
from rest_framework import routers

from notes_app.views import NoteViewSet

router = routers.DefaultRouter()
router.register(r'notes', NoteViewSet, basename='note')

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include(router.urls)),
]
