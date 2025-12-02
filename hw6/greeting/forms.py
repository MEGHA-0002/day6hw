from django import forms
class Contact(forms.Form):
  full_name=forms.CharField(widget=forms.TextInput)
  email=forms.CharField(widget=forms.EmailInput)
  phone=forms.CharField(widget=forms.TextInput)