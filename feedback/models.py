from django.db import models
from django.conf import settings
from main.models import Product

class Feedback(models.Model):
    STATUS_CHOICES = [
        ('pending', 'На модерации'),
        ('approved', 'Одобрен'),
        ('rejected', 'Отклонен'),
    ]

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL, 
        on_delete=models.CASCADE, 
        related_name='feedbacks'
    )
    product = models.ForeignKey(
        'main.Product', 
        on_delete=models.CASCADE, 
        null=True, 
        blank=True, 
        related_name='feedbacks'
    )
    title = models.CharField(max_length=150, blank=True, null=True)
    content = models.TextField()
    pros = models.TextField(blank=True, null=True)
    cons = models.TextField(blank=True, null=True)
    rating = models.PositiveSmallIntegerField(default=5)
    tags = models.CharField(max_length=200, blank=True, null=True)  
    is_anonymous = models.BooleanField(default=False)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='pending')
    likes = models.ManyToManyField(
        settings.AUTH_USER_MODEL, 
        related_name='liked_feedbacks', 
        blank=True
    )
    dislikes = models.ManyToManyField(
        settings.AUTH_USER_MODEL, 
        related_name='disliked_feedbacks', 
        blank=True
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.user.username if not self.is_anonymous else 'Аноним'} - {self.rating}/5 - {self.title or 'Без заголовка'}"