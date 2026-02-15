from django.db import models
from main import User

class Feedback(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)  
    content = models.TextField()  
    rating = models.PositiveIntegerField(default=1)  
    created_at = models.DateTimeField(auto_now_add=True)  
    updated_at = models.DateTimeField(auto_now=True)  

    def __str__(self):
        return f"{self.user.username} ({self.rating}): {self.content[:20]}"