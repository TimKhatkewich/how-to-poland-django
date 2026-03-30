from .models import Initiative

def favorite_initiatives(request):
    favorites_ids = request.session.get('favorites', [])
    
    if favorites_ids:
        favorite_items = Initiative.objects.filter(id__in=favorites_ids)[:5]
        remaining_count = max(0, len(favorites_ids) - 5)
    else:
        favorite_items = Initiative.objects.none()
        remaining_count = 0
    
    return {
        'favorite_initiatives': favorite_items,
        'favorites_ids': favorites_ids,
        'favorites_remaining': remaining_count,
    }
