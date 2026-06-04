import requests
from django.shortcuts import render
from django.http import HttpResponse

def show_all_content(request):
    # Ini adalah URL tempat REST API utama berada (bukan aplikasi consumer ini)
    url = 'http://127.0.0.1:8001/content/' 
    
    try:
        response = requests.get(url)
        if response.status_code == 200:
            data_json = response.json()
            # Pastikan nama template sesuai dengan file .html milikmu
            return render(request, 'consume_content/show_content.html', {'data': data_json})
        else:
            return HttpResponse(f"API Error {response.status_code}: Halaman tidak ditemukan.", status=response.status_code)
    except requests.exceptions.ConnectionError:
        return HttpResponse("Gagal terhubung ke REST API Server. Apakah server port 8000 sudah dinyalakan?", status=500)