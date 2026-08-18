from django.db import models
from django.contrib.auth.models import User

class Review(models.Model):
    # Opções de Status
    DRAFT = 0
    PUBLISHED = 1
    STATUS_CHOICES = (
        (DRAFT, 'Draft'),
        (PUBLISHED, 'Published'),
    )

    # Opções de Rating
    BAD = 1
    POOR = 2
    FAIR = 3
    GOOD = 4
    EXCELLENT = 5
    EXCEPTIONAL = 6
    RATING_CHOICES = (
        (BAD, 'BAD'),
        (POOR, 'POOR'),
        (FAIR, 'FAIR'),
        (GOOD, 'GOOD'),
        (EXCELLENT, 'EXCELLENT'),
        (EXCEPTIONAL, 'EXCEPTIONAL'),
    )

    title = models.CharField(max_length=200)
    status = models.IntegerField(choices=STATUS_CHOICES, default=DRAFT)
    body = models.TextField()
    
    # Relação com a tabela User (author_id)
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name='reviews')
    
    rating = models.IntegerField(choices=RATING_CHOICES)
    published_at = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title
