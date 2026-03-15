from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView
from .models import Initiative
from .forms import InitiativeForm
from django.shortcuts import render, redirect

def home_view(request):
    featured = Initiative.objects.filter(is_featured=True)[:3]
    items = Initiative.objects.all()
    
    sort = request.GET.get('sort')
    if sort == 'nowe':
        items = items.order_by('-created_at')
    elif sort == 'popularne':
        items = items.order_by('-likes')
    elif sort == 'kategoria':
        items = items.order_by('category')

    return render(request, 'home.html', {
        'featured': featured,
        'items': items
    })

def initiative_list(request):
    sort = request.GET.get('sort')
    
    items = Initiative.objects.all()

    if sort == 'popularne':
        items = items.order_by('-likes')
    elif sort == 'nowe':
        items = items.order_by('-created_at')
    elif sort == 'kategoria':
        items = items.order_by('category')

    featured = Initiative.objects.filter(is_featured=True)[:3] 

    return render(request, 'initiatives/initiative_list.html', {
        'items': items,
        'featured': featured
    })

def initiative_add(request):
    if request.method == 'POST':
        form = InitiativeForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('initiative_list')  
    else:
        form = InitiativeForm()
    
    return render(request, 'initiatives/form.html', {'form': form})
from django.shortcuts import get_object_or_404

def initiative_detail(request, pk):
    initiative = get_object_or_404(Initiative, pk=pk)
    return render(request, 'initiatives/detail.html', {'initiative': initiative})