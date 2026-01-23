from django.shortcuts import render
from .models import Initiative

# Create your views here.


def home_view(request):
    featured_initiatives = Initiative.objects.filter(
        is_featured=True
    ).order_by('-created_at')[:5]

    recommended_contests = Initiative.objects.filter(
        category="KONKURS"
    ).order_by('-created_at')[:5]

    local_opportunities = Initiative.objects.filter(
        category="KONKURS"
    ).order_by('-created_at')[:5]

    context = {
        'featured_initiatives': featured_initiatives,
        'recommended_contests': recommended_contests,
        'local_opportunities': local_opportunities,
        'page_title': 'How to Poland - twoje Możliwości',
    }

from django.shortcuts import render
from .models import Initiative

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