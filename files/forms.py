from django import forms
from django.conf import settings
from .models import UploadedFile


class UploadFileForm(forms.ModelForm):
    class Meta:
        model = UploadedFile
        fields = ['title', 'description', 'file']
        widgets = {
            'title': forms.TextInput(attrs={
                'placeholder': 'Enter a title for your file',
                'class': 'form-input',
            }),
            'description': forms.Textarea(attrs={
                'placeholder': 'Optional description',
                'rows': 3,
                'class': 'form-input',
            }),
            'file': forms.ClearableFileInput(attrs={
                'class': 'form-input',
            }),
        }

    def clean_file(self):
        file = self.cleaned_data.get('file')
        if file:
            if file.size > settings.MAX_UPLOAD_SIZE:
                max_mb = settings.MAX_UPLOAD_SIZE / (1024 * 1024)
                raise forms.ValidationError(
                    f"File size exceeds the {max_mb:.0f} MB limit."
                )
        return file

    def clean_title(self):
        title = self.cleaned_data.get('title', '').strip()
        if not title:
            raise forms.ValidationError("Title is required.")
        if len(title) < 3:
            raise forms.ValidationError(
                "Title must be at least 3 characters."
            )
        return title
