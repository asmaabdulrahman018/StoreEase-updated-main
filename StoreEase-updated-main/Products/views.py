from django.shortcuts import render
from .models import Product

def product(request):
    return render(request, 'Products/product.html')


def products(request):
    query = request.GET.get('q')           
    min_price = request.GET.get('min_price')  
    max_price = request.GET.get('max_price')  


    if query:
        pro = Product.objects.filter(name__icontains=query)
    else:
        pro = Product.objects.all()

    if min_price and max_price:
        try:
            min_val = float(min_price)
            max_val = float(max_price)
            if min_val <= max_val:
                pro = pro.filter(price__range=(min_val, max_val))
        except ValueError:
            pass
    else:
        if min_price:
            try:
                pro = pro.filter(price__gte=float(min_price))
            except ValueError:
                pass
        if max_price:
            try:
                pro = pro.filter(price__lte=float(max_price))
            except ValueError:
                pass

    return render(
        request,
        'Products/products.html',
        {'pro': pro, 'query': query, 'min_price': min_price, 'max_price': max_price}
    )
