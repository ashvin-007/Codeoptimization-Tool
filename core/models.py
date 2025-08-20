from django.db import models
from django.contrib.auth.models import User

# Create your models here.
# LANGUAGE_CHOICES = [
#     ('python', 'Python'),
#     ('java', 'Java'),
#     ('javascript', 'JavaScript'),
#     ('c', 'C'),
#     ('cpp', 'C++'),
#     ('php', 'PHP'),
#     ('html', 'HTML'),
#     ('css', 'CSS'),
# ]
class CodeReview(models.Model):
    user=models.ForeignKey(User,on_delete=models.CASCADE)
    question = models.TextField(help_text="Enter your code, question, or prompt here.")
    # code=models.TextField()
    # language=models.CharField(max_length=100,choices=LANGUAGE_CHOICES)
    optimized_code=models.TextField()
    created_at=models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"Review by {self.user.username} on {self.created_at}"