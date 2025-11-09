from django import forms

class CheckoutForm(forms.Form):
    full_name = forms.CharField(max_length=100, label="Full Name")
    address = forms.CharField(max_length=200, label="Address")
    phone = forms.CharField(max_length=15, label="Phone Number")
    email = forms.EmailField(label="Email")
