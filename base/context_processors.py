from base.models import Category


def get_categories(request):
    data=Category.objects.all()
  
    return {'categories':data}


