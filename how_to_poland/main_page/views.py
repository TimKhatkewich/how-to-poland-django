from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView
from .models import Initiative
from .forms import InitiativeForm
from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Q
from django.http import JsonResponse
import json

def initiative_list(request):
    sort = request.GET.get('sort')
    search = request.GET.get('search', '')
    
    items = Initiative.objects.all()
    
    if search:
        items = items.filter(Q(title__icontains=search) | Q(content__icontains=search))

    if sort == 'popularne':
        items = items.order_by('-likes')
    elif sort == 'nowe':
        items = items.order_by('-created_at')
    elif sort == 'kategoria':
        items = items.order_by('category')

    featured = Initiative.objects.filter(is_featured=True)[:3]
    
    favorites = request.session.get('favorites', [])

    return render(request, 'initiative_list.html', {
        'items': items,
        'featured': featured,
        'search': search,
        'favorites': favorites
    })

def initiative_add(request):
    if request.method == 'POST':
        form = InitiativeForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('initiative_list')  
    else:
        form = InitiativeForm()
    
    return render(request, 'form.html', {'form': form})

def initiative_detail(request, pk):
    initiative = get_object_or_404(Initiative, pk=pk)
    favorites = request.session.get('favorites', [])
    is_favorite = pk in favorites
    
    return render(request, 'detail.html', {
        'initiative': initiative,
        'is_favorite': is_favorite
    })

def like_initiative(request, pk):
    """Toggle like for an initiative (AJAX)"""
    if request.method == 'POST':
        initiative = get_object_or_404(Initiative, pk=pk)
        
        if request.session.get('liked_' + str(pk), False):
            initiative.likes -= 1
            request.session['liked_' + str(pk)] = False
        else:
            initiative.likes += 1
            request.session['liked_' + str(pk)] = True
        
        initiative.save()
        request.session.modified = True
        
        return JsonResponse({
            'success': True,
            'likes': initiative.likes,
            'liked': request.session['liked_' + str(pk)]
        })
    
    return JsonResponse({'success': False}, status=400)

def add_to_favorites(request, pk):
    """Toggle favorite for an initiative"""
    initiative = get_object_or_404(Initiative, pk=pk)
    
    if 'favorites' not in request.session:
        request.session['favorites'] = []
    
    favorites = request.session['favorites']
    
    if pk in favorites:
        favorites.remove(pk)
        is_favorite = False
    else:
        favorites.append(pk)
        is_favorite = True
    
    request.session['favorites'] = favorites
    request.session.modified = True
    
    if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        return JsonResponse({
            'success': True,
            'is_favorite': is_favorite,
            'message': 'Dodano do ulubionych' if is_favorite else 'Usunięto z ulubionych'
        })
    
    return redirect('initiative_detail', pk=pk)

def favorites_list(request):
    """Display all favorite initiatives"""
    favorites_ids = request.session.get('favorites', [])
    
    if favorites_ids:
        items = Initiative.objects.filter(id__in=favorites_ids)
    else:
        items = Initiative.objects.none()
    
    return render(request, 'favorites.html', {
        'items': items,
        'favorites': favorites_ids
    })