from django.shortcuts import render, get_object_or_404
from .models import Phone


def index(request):
    return render(request, 'index.html')


def catalog(request):
    # Получаем параметр сортировки из GET-запроса
    sort = request.GET.get('sort', 'name')

    # Получаем все телефоны
    phones = Phone.objects.all()

    # Применяем сортировку в зависимости от параметра
    if sort == 'name':
        phones = phones.order_by('name')  # По названию (А-Я)
    elif sort == 'min_price':
        phones = phones.order_by('price')  # По возрастанию цены (дешевые сначала)
    elif sort == 'max_price':
        phones = phones.order_by('-price')  # По убыванию цены (дорогие сначала)

    # Передаем телефоны и текущую сортировку в шаблон
    context = {
        'phones': phones,
        'sort': sort
    }
    return render(request, 'catalog.html', context)


def phone_detail(request, slug):
    phone = get_object_or_404(Phone, slug=slug)
    return render(request, 'phone_detail.html', {'phone': phone})