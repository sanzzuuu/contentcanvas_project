from django.shortcuts import render,HttpResponse,redirect
from django.http import HttpResponse
from base.models import Category,Article
from.forms import RegistrationForm
from django.contrib.auth.forms import AuthenticationForm
from django.contrib import auth
from django.contrib.auth import authenticate,login as login_view,logout as user_logout
from django.contrib.auth.decorators import login_required


#Create your views here.

def home(request):
    a={
        'articles':Article.objects.filter(status='published',is_trending=True).order_by('-updated_at'),
        'not_trending':Article.objects.filter(is_trending=False),
        'not_pub_trend':Article.objects.filter(status='draft',is_trending=False),
        'drafts':Article.objects.filter(status='draft')

    }
    return render(request,'home.html',a) 

def category_view(request,cat):
    b=Category.objects.get(category_name=cat)
    context={
        'articles':Article.objects.filter(category=b.id),
        'Category':b
    }
    return render(request,'category.html',context)       


@login_required(login_url="login")
def articles(request, info):
    con = {
        'article': Article.objects.get(slug=info)
    }
    return render(request, 'singlearticle.html', con)


def temp1(request):
    return render(request,'temp1.html')

def temp2(request):
    return render(request,'temp2.html')

def register(request):
    if request.method=='POST':
        form=RegistrationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
        else:
            return render(request,'register.html',{'form':form})

    form=RegistrationForm()

 
    return render(request,'register.html',{'form':form})

def user_login(request):
    if request.method=='POST':
        form=AuthenticationForm(request, request.POST)
        if form.is_valid():
            username=form.cleaned_data['username']
            password=form.cleaned_data['password']
            user =auth.authenticate(username=username,password=password)
            if user is not None:
                auth.login(request,user)
                return redirect('home')
            
        else:
            return render(request,'login.html',{'form':form})
        
    form=AuthenticationForm()
    return render(request,'login.html',{'form':form})

def user_logout(request):
    auth.logout(request)
    return redirect('home')
