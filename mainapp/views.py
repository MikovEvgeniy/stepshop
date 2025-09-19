from django.shortcuts import render

def index(request):
    return render(request, 'index.html')


def contacts(request):
    title = 'Контакты - StepShop'
    context = {'title': title,}

    return render(request, 'contacts.html', context)


def about(request):
    return render(request, 'about.html')


def product(request):
    return render(request, 'product.html')


def products(request):
    return render(request, 'products.html')