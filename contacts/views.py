from django.shortcuts import render, redirect
from .models import Contact

def contact_list(request):
    contacts = Contact.objects.all()
    return render(request, 'contacts/contact_list.html', {'contacts': contacts})

def contact_create(request):
    if request.method == 'POST':
        Contact.objects.create(
            name=request.POST['name'],
            phone=request.POST['phone'],
            email=request.POST['email']
        )
        return redirect('contact_list')
    return render(request, 'contacts/contact_form.html')

def contact_delete(request, id):
    Contact.objects.get(id=id).delete()
    return redirect('contact_list')
