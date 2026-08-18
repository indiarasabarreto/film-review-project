
from django.shortcuts import render, get_object_or_404
from .models import Review

# 1. Página de Lista de Reviews Públicas
def review_list(request):
    reviews = Review.objects.filter(status=Review.PUBLISHED).order_by('-published_at')
    return render(request, 'reviews/review_list.html', {'reviews': reviews})

# 2. Página de Detalhe da Review
def review_detail(request, pk):
    review = get_object_or_404(Review, pk=pk, status=Review.PUBLISHED)
    return render(request, 'reviews/review_detail.html', {'review': review})