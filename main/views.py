from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect
from .forms import FileUploadForm


def upload_file(request):
    if request.method == 'POST':
        form = FileUploadForm(request.POST, request.FILES)
        if form.is_valid():
            uploaded_file = form.save()  # saqlaydi
            return render(request, 'success.html', {'file': uploaded_file})
    else:
        form = FileUploadForm()

    return render(request, 'upload.html', {'form': form})
