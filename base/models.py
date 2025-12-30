from django.db import models
from django.contrib.auth.models import User
from django.contrib import admin


# Create your models here.

class Category(models.Model):
    category_name =  models.CharField(max_length=200)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)


    def __str__(self):
        return self.category_name
    
Status_choices=(
    ('draft','Draft'),
    ('published','Published'),
)
    
class Article(models.Model):
    title = models.CharField(max_length=1000)
    slug = models.SlugField(max_length=1000)
    short_desc = models.TextField(max_length=1000)
    detail_desc = models.TextField(max_length=1000)
    author = models.ForeignKey(to=User, on_delete=models.CASCADE)
    category = models.ForeignKey(to=Category, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    image= models.ImageField(upload_to='contentcanvas/media')  
    status = models.CharField(max_length=20, choices=Status_choices) 
    is_trending = models.BooleanField(default=False)

    def __str__(self):
        return self.title
    
