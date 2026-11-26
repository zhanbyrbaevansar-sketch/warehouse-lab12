import logging
from django.shortcuts import render, redirect
from .models import Product
from .forms import ProductForm

logger = logging.getLogger(__name__)

def index(request):
    form = ProductForm(request.POST or None)

    if request.method == 'POST':
        if form.is_valid():
            product = form.save()

            logger.info("Тауар тіркелді. ID: %s", product.id)

            if product.low_stock:
                logger.warning("Қор аз. ID: %s", product.id)

            return redirect('index')

    products = Product.objects.all()

    return render(request, 'index.html', {
        'form': form,
        'products': products
    })