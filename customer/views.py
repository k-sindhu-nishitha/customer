

# Create your views here.

from django.shortcuts import render, redirect, get_object_or_404
from .models import Customer
from .forms import CustomerForm

# READ
def customer_list(request):
    customers = Customer.objects.all()
    return render(request, 'list.html', {'customers': customers})

# CREATE
def customer_create(request):
    form = CustomerForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('customer_list')
    return render(request, 'form.html', {'form': form})

# UPDATE
def customer_update(request, pk):
    customer = get_object_or_404(Customer, pk=pk)
    form = CustomerForm(request.POST or None, instance=customer)
    if form.is_valid():
        form.save()
        return redirect('customer_list')
    return render(request, 'form.html', {'form': form})

# DELETE
def customer_delete(request, pk):
    customer = get_object_or_404(Customer, pk=pk)
    if request.method == 'POST':
        customer.delete()
        return redirect('customer_list')
    return render(request, 'delete_confirm.html', {'customer': customer})
