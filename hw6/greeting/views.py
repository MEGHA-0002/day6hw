from django.shortcuts import render
from .forms import Contact as ContactForm
from .models import Contact

def greeting(request):
    message = ""
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            con = Contact()
            con.full_name = form.cleaned_data['full_name']
            con.email = form.cleaned_data['email']
            con.phone = form.cleaned_data['phone']
            con.save()
            message = f"Thank you, {con.full_name}, for submitting your contact information!"
            form = ContactForm()  # reset form
    else:
        form = ContactForm()
    return render(request, 'contact_form.html', {'form': form, 'message': message})
