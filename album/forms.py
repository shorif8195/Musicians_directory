from django import forms

from .models import Album

class AlbumForm(forms.ModelForm):
    class Meta:
        model= Album
        fields = '__all__'

        widgets= {
            'album_date': forms.DateTimeInput(attrs={'type':'datetime-local'})
        }
    
