from gc import get_objects

from django.shortcuts import render

from phones.models import Phone


def show_catalog(request):
    template = 'catalog.html'

    sort = request.GET.get('sort')
    phones = Phone.objects.all()

    if sort == 'name':
        phones = phones.order_by('name')
    elif sort == 'min_price':
        phones = phones.order_by('price')
    elif sort == 'max_price':
        phones = phones.order_by('-price')

    context = {
        'phones': phones,
    }

    return render(request, template, context)


def show_product(request, slug):
    template = 'product.html'

    context = {
        'phone': Phone.objects.filter(slug__contains=slug).first()
    }

    return render(request, template, context)
