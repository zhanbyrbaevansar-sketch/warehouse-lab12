from django import forms
from .models import Product

class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ['name', 'quantity', 'min_quantity']
        labels = {
            'name': 'Тауар атауы',
            'quantity': 'Тауар саны',
            'min_quantity': 'Ең аз қор мөлшері',
        }