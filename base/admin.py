from django.contrib import admin
from base.models import Category
from base.models import Article

# Register your models here.

class CategoryAdmin(admin.ModelAdmin):
    list_display= ('id','category_name','created_at','updated_at') 
    
admin.site.register(Category,CategoryAdmin)


class ArticleAdmin(admin.ModelAdmin):
    list_display= ('id','title','author','category','created_at','updated_at','status','is_trending')
    prepopulated_fields={'slug':['title']}
admin.site.register(Article,ArticleAdmin)


