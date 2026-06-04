from django.shortcuts import render, get_object_or_404
from .forms import AddressForm, PenggunaForm , ContentForm
from .models import Pengguna
from django.http import JsonResponse
from .forms import SearchPenggunaByStateForm
from django.shortcuts import render, redirect
from .forms import DokumenForm

def unggah_dokumen(request):
    if request.method == 'POST':
        
        form = DokumenForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('entry:unggah_dokumen') 
    else:
        form = DokumenForm()
    return render(request, 'entry/unggah_dokumen.html', {'form': form})


def search_pengguna_by_state(request):
    pesan = None
    pesan = None
    tampil = None
    form = None
    listpengguna = None
    status = None
    if request.method == 'POST':
        form = SearchPenggunaByStateForm(request.POST)
        if form.is_valid():
            state = form.cleaned_data['state']
            listpengguna = Pengguna.objects.filter(state=state)

            if listpengguna is None:
                pesan = "Data Pengguna tidak ditemukan"
                status = True
            else:
                tampil = True
    else:
        form = SearchPenggunaByStateForm()

    context = {
        'form': form,
        'tampil': tampil,
        'pesan': pesan,
        'status': status,
        'list_pengguna': listpengguna,
    }
    return render(request, 'entry/list_pengguna.html', context=context)

# Create your views here.
def set_data_entry(request): 
    return render(request, 'entry/input_data.html')

def set_pengguna(request):
    list_pengguna = Pengguna.objects.all().order_by('-id')
    context = None
    form = AddressForm(None)
    if request.method == "POST":
        form = PenggunaForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data['email']
            request.session['email'] = email
            request.session.modified = True
            form.save()
            list_pengguna = Pengguna.objects.all().order_by('-id')
            context = {
                'form': form,
                'list_pengguna': list_pengguna,
                'email' : email,
            }
            return render(request, 'entry/input_data.html', context)
    else:
        context = {
            'form': form,
            'list_pengguna': list_pengguna,
        }
        return render(request, 'entry/input_data.html', context)

def view_pengguna(request, id):
    try:
        pengguna = Pengguna.objects.get(pk=id)
        return render(request, 'entry/pengguna_detail.html', {'user_id': pengguna.id})
    except Pengguna.DoesNotExist:
        return JsonResponse({'error': 'User not found'}, status=404)

def set_content(request):
    form = ContentForm(None)
    context = None
    pengguna = None
    if request.session.get('email', None):
        email = request.session.get('email', None)
        pengguna = Pengguna.objects.get(email=email)
        initial_data = {'author': pengguna}
        form = ContentForm(initial=initial_data)

    if request.method == 'POST':
        form = ContentForm(request.POST)
        if form.is_valid():
            form.save()
        context = {
            'form': form,
        }
        return render(request, 'entry/content.html', context)

    else:
        context = {
            'form': form,
            'email':email,
            'pengguna':pengguna,
        }
        return render(request, 'entry/content.html', context)   

def get_pengguna_detail_api(request, user_id):
    try:
        pengguna = Pengguna.objects.get(pk=user_id)
        data = {
            'email': pengguna.email,
            'address_1': pengguna.address_1,
            'address_2': pengguna.address_2,
            'city': pengguna.city,
            'state': pengguna.state,
            'zip_code': pengguna.zip_code,
            'tanggal_join': pengguna.tanggal_join.strftime('%Y-%m-%d')  # Format date as string
        }
        return JsonResponse(data)
    except Pengguna.DoesNotExist:
        return JsonResponse({'error': 'User not found'}, status=404)