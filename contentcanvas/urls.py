
from django.contrib import admin
from django.urls import path
from base import views
from django.conf import settings
from django.conf.urls.static import static



urlpatterns = [
    path('admin/', admin.site.urls),
    path('',views.home,name='home'),
    path('category/<cat>/',views.category_view,name='category_view'),
    path('articles/<info>/',views.articles,name='single_article'),
    path('register/',views.register,name="register"),
    path('login/',views.user_login,name="login"),
    path('logout/',views.user_logout,name='logout')
]+static(settings.MEDIA_URL,document_root=settings.MEDIA_ROOT)
