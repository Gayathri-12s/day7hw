


from django.shortcuts import render, redirect
from .models import Customer
from .forms import LoginModelForm
def greeting(request):
    if request.method == 'POST':
        form = LoginModelForm(request.POST)
        if form.is_valid():
            form.save()
            all_customers = Customer.objects.all().values('name', 'email').order_by('name')
            return render(request, 'customers.html', {'all_customers': all_customers })
            
           
    else:
        form = LoginModelForm()
    return render(request,'add_customers.html',{'form':form})


def Customers_page(request):
    # all_customers = Customer.objects.all().values('name', 'email').order_by('name')
    return render(request, 'customers.html')

    
def filtered_customers(request):
    filtered_customers = Customer.objects.filter(email__endswith='@example.com').values('name', 'email')
    
    return render(request, 'filtered.html', {'filtered_customers': filtered_customers })
    
    