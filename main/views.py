from django.shortcuts import render
from .forms import FileUploadForm
from rest_framework import viewsets, parsers
from drf_spectacular.utils import extend_schema
from .models import UploadedFile
from .serializers import UploadedFileSerializer


def upload_file(request):
    if request.method == 'POST':
        form = FileUploadForm(request.POST, request.FILES)
        if form.is_valid():
            uploaded_file = form.save()  # saqlaydi
            return render(request, 'success.html', {'file': uploaded_file})
    else:
        form = FileUploadForm()

    return render(request, 'upload.html', {'form': form})


class UploadedFileViewSet(viewsets.ModelViewSet):
    """
    ViewSet for uploading and managing files.
    """
    queryset = UploadedFile.objects.all()
    serializer_class = UploadedFileSerializer
    parser_classes = [parsers.MultiPartParser, parsers.FormParser]

    @extend_schema(
        summary="Upload a new file",
        description="Upload a file with a title. Supports any file type.",
        request={
            'multipart/form-data': {
                'type': 'object',
                'properties': {
                    'title': {
                        'type': 'string',
                        'description': 'Title for the uploaded file'
                    },
                    'file': {
                        'type': 'string',
                        'format': 'binary',
                        'description': 'File to upload'
                    }
                },
                'required': ['title', 'file']
            }
        },
        responses={201: UploadedFileSerializer}
    )
    def create(self, request, *args, **kwargs):
        return super().create(request, *args, **kwargs)

    @extend_schema(
        summary="List all uploaded files",
        description="Retrieve a list of all uploaded files",
    )
    def list(self, request, *args, **kwargs):
        return super().list(request, *args, **kwargs)

    @extend_schema(
        summary="Get file details",
        description="Retrieve details of a specific uploaded file by ID",
    )
    def retrieve(self, request, *args, **kwargs):
        return super().retrieve(request, *args, **kwargs)

    @extend_schema(
        summary="Update file",
        description="Update an existing file's title or replace the file",
    )
    def update(self, request, *args, **kwargs):
        return super().update(request, *args, **kwargs)

    @extend_schema(
        summary="Delete file",
        description="Delete an uploaded file",
    )
    def destroy(self, request, *args, **kwargs):
        return super().destroy(request, *args, **kwargs)

