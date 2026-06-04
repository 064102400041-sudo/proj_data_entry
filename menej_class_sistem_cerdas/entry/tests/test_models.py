from django.test import TestCase
from entry.models import Pengguna
"""
class YourTestClass(TestCase):
"""
class PenggunaModelTest(TestCase):    
    @classmethod
    def setUpTestData(cls):
        """
        email = models.EmailField()
        password = models.CharField(max_length=100)
        address_1 = models.TextField()
        """
        print("setupTestData dijalankan")
        Pengguna.objects.create(email='aku@gmail.com', password='pwdkurumit',  address_1='kampus A Usakti, Grogol')
        pass

    def test_email_label(self):
        print('test email label dijalankan')
        pengguna = Pengguna.objects.get(id=1)
        field_label = pengguna._meta.get_field('email').verbose_name
        self.assertEqual(field_label, 'email')

    def test_password_max_length(self):
        print('test password_max_length dijalankan')
        pengguna = Pengguna.objects.get(id=1)
        max_length = pengguna._meta.get_field('password').max_length
        self.assertEqual(max_length, 100)

    def test_object_name_is_email(self):
        print('test_object_name_is_email dijalankan')
        pengguna = Pengguna.objects.get(id=1)
        expected_object_name = f'{pengguna.email}'
        self.assertEqual(str(pengguna), expected_object_name)
