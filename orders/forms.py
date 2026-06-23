from django import forms
from .models import Order

class OrderCreateForm(forms.ModelForm):
    class Meta:
        model = Order
        # These are the fields we want the user to fill out at checkout
        fields = ['first_name', 'last_name', 'email', 'address', 'postal_code', 'city']