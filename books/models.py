# from django.db import models
# from datetime import datetime

# # Create your models here.
# class Book(models.Model):
#     title = models.CharField(max_length=70)
#     author = models.CharField(max_length=100)
#     description = models.TextField(max_length=1000, blank=True)
#     isbn = models.CharField(max_length=100)
#     publish_date = models.DateField()
#     number_of_pages = models.PositiveIntegerField()
#     available = models.BooleanField(default=True)
#     created_at = models.DateTimeField(default=datetime.now, blank=True)
    
#     def __str__(self):
#         return self.title




from django.db import models


class Book(models.Model):
    title = models.CharField(max_length=200)
    author = models.CharField(max_length=150)
    description = models.TextField()
    isbn = models.CharField(max_length=20, unique=True)
    publish_date = models.DateField()
    number_of_pages = models.PositiveIntegerField()
    available = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["title"]
        verbose_name = "Book"
        verbose_name_plural = "Books"

    def __str__(self):
        return self.title