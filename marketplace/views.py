
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q

from .models import Product
from .forms import ProductForm


@login_required
def product_list(request):

    products = Product.objects.select_related(
        'farmer',
        'farmer__profile'
    ).all().order_by('-created_at')

    search_query = request.GET.get('search', '').strip()
    category = request.GET.get('category', '').strip()
    location = request.GET.get('location', '').strip()
    sort = request.GET.get('sort', '').strip()

    # Search products
    if search_query:
        products = products.filter(
            Q(name__icontains=search_query) |
            Q(description__icontains=search_query)
        )

    # Filter by category
    if category:
        products = products.filter(category=category)

    # Filter by farmer location
    if location:
        products = products.filter(
            farmer__profile__location__icontains=location
        )

    # Sort products by price
    if sort == 'price_low':
        products = products.order_by('price')

    elif sort == 'price_high':
        products = products.order_by('-price')

    elif sort == 'newest':
        products = products.order_by('-created_at')

    elif sort == 'oldest':
        products = products.order_by('created_at')

    return render(
        request,
        'marketplace/product_list.html',
        {
            'products': products,
            'search_query': search_query,
            'selected_category': category,
            'selected_location': location,
            'selected_sort': sort,
            'categories': Product.CATEGORY_CHOICES,
        }
    )


@login_required
def add_product(request):

    profile = getattr(request.user, 'profile', None)

    if not profile or profile.role != 'farmer':
        messages.error(request, 'Only farmers can add products.')
        return redirect('product_list')

    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES)

        if form.is_valid():
            product = form.save(commit=False)
            product.farmer = request.user
            product.save()

            messages.success(request, 'Product added successfully!')
            return redirect('my_products')

    else:
        form = ProductForm()

    return render(
        request,
        'marketplace/add_product.html',
        {'form': form}
    )


@login_required
def my_products(request):

    profile = getattr(request.user, 'profile', None)

    if not profile or profile.role != 'farmer':
        messages.error(request, 'Only farmers can manage products.')
        return redirect('product_list')

    products = Product.objects.filter(
        farmer=request.user
    ).order_by('-created_at')

    return render(
        request,
        'marketplace/my_products.html',
        {'products': products}
    )


@login_required
def edit_product(request, product_id):

    profile = getattr(request.user, 'profile', None)

    if not profile or profile.role != 'farmer':
        messages.error(request, 'Only farmers can edit products.')
        return redirect('product_list')

    product = get_object_or_404(
        Product,
        pk=product_id,
        farmer=request.user
    )

    form = ProductForm(
        request.POST or None,
        request.FILES or None,
        instance=product
    )

    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Product updated successfully.')
        return redirect('my_products')

    return render(
        request,
        'marketplace/add_product.html',
        {'form': form, 'editing': True}
    )


@login_required
def delete_product(request, product_id):

    profile = getattr(request.user, 'profile', None)

    if not profile or profile.role != 'farmer':
        messages.error(request, 'Only farmers can delete products.')
        return redirect('product_list')

    product = get_object_or_404(
        Product,
        pk=product_id,
        farmer=request.user
    )

    if request.method == 'POST':
        product.delete()
        messages.success(request, 'Product removed successfully.')

    return redirect('my_products')

@login_required
def product_detail(request, product_id):

    product = get_object_or_404(
        Product.objects.select_related(
            'farmer',
            'farmer__profile'
        ),
        id=product_id
    )

    return render(
        request,
        'marketplace/product_detail.html',
        {'product': product}
    )

@login_required
def product_detail(request, product_id):

    product = get_object_or_404(
        Product.objects.select_related(
            'farmer',
            'farmer__profile'
        ),
        pk=product_id
    )

    return render(
        request,
        'marketplace/product_detail.html',
        {
            'product': product
        }
    )

@login_required
def product_detail(request, product_id):

    product = get_object_or_404(
        Product.objects.select_related(
            'farmer',
            'farmer__profile'
        ),
        pk=product_id
    )

    return render(
        request,
        'marketplace/product_detail.html',
        {
            'product': product
        }
    )
