from django.shortcuts import render,redirect

# Create your views here.
from . import forms
from .models import Album
def add_album(request):

    if request.method == 'POST':
        album_form = forms.AlbumForm(request.POST)
        if album_form.is_valid():
            album_form.save()
            return redirect('homepage')
        
    else:
        album_form = forms.AlbumForm()

        return render(request,'add_album.html',{'form':album_form})
    
def edit_album(request,id):
    album = Album.objects.get(pk=id)
    

    if request.method == 'POST':
        album_form = forms.AlbumForm(request.POST,instance=album)
        if album_form.is_valid():
            album_form.save()
            return redirect('homepage')
        
    else:
        album_form = forms.AlbumForm(instance=album)
        return render(request,'add_album.html',{'form':album_form})
    

        

def delete_album(request,id):
    delete_album = Album.objects.get(pk=id)
    delete_album.delete()
    return redirect('homepage')