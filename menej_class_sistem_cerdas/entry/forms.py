from django import forms
from .models import Pengguna, Content
from django import forms
from .models import Dokumen

STATES = (
    ('', 'Choose...'),
    ('DKI', 'Daerah Khusus Ibu Kota'),
    ('DIY', 'Daerah Istimewa Yogyakarta'),
    ('JaBar', 'Jawa Barat')
)


class DokumenForm(forms.ModelForm):
    class Meta:
        model = Dokumen
        fields = ['nama', 'file']

class SearchPenggunaByStateForm(forms.Form):
    state = forms.ChoiceField(choices=STATES)

class AddressForm(forms.Form):
    email = forms.CharField(widget=forms.TextInput(attrs={'placeholder': 'Email'}))
    password = forms.CharField(widget=forms.PasswordInput())
    address_1 = forms.CharField(
        label='Address',
        widget=forms.TextInput(attrs={'placeholder': '1234 Main St'})
    )
    address_2 = forms.CharField(
        widget=forms.TextInput(attrs={'placeholder': 'Apartment, studio, or floor'})
    )
    city = forms.CharField()
    state = forms.ChoiceField(choices=STATES)
    zip_code = forms.CharField(label='Zip')
    check_me_out = forms.BooleanField(required=False)

class PenggunaForm(forms.ModelForm):
    state = forms.ChoiceField(choices=STATES)

    class Meta:
        model = Pengguna
        exclude =['tanggal_join',]

class ContentForm(forms.ModelForm):
    class Meta:
        model = Content
        fields = '__all__'
        widgets = {
            'author': forms.Select(attrs={'class': 'form-select'}), # Jika dropdown
            'summary': forms.Textarea(attrs={'class': 'form-control', 'rows': 5}), # Kotak teks
            'is_public': forms.CheckboxInput(attrs={'class': 'form-check-input'}), # Kotak centang
        }