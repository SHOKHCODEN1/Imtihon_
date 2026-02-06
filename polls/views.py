from django.shortcuts import render , get_object_or_404
from .models import Loptop


# Create your views here.

def home_page_view(request):
    new = Loptop.objects.all()
    four_first = Loptop.objects.all()[0:4]
    four_second = Loptop.objects.all()[0:6]
    four_thurd = Loptop.objects.all()[2:4]

    print(new)
    context = {
        'new': new , 
        'four_first':four_first ,
        'four_second':four_second,
        'four_thurd':four_thurd,
    }
    return render(request, 'index.html', context)


def news_detail(request, id):
    new = get_object_or_404(Loptop, id=id)
    return render(request, 'laptop_detail.html', {'new': new})

