from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import UploadedFile
from .forms import UploadFileForm


def file_list(request):
    if request.method == 'POST':
        form = UploadFileForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, 'File uploaded successfully!')
            return redirect('file_list')
    else:
        form = UploadFileForm()

    files = UploadedFile.objects.all()
    return render(request, 'files/file_list.html', {
        'form': form,
        'files': files,
    })


def file_delete(request, pk):
    uploaded_file = get_object_or_404(UploadedFile, pk=pk)
    if request.method == 'POST':
        uploaded_file.file.delete()
        uploaded_file.delete()
        messages.success(request, 'File deleted.')
        return redirect('file_list')
    return render(request, 'files/confirm_delete.html', {
        'uploaded_file': uploaded_file,
    })
