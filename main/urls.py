from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import upload_file, UploadedFileViewSet

router = DefaultRouter()
router.register(r'files', UploadedFileViewSet, basename='uploadedfile')

urlpatterns = [
    path('', upload_file, name='upload_file'),
    path('api/', include(router.urls)),
]