
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db import transaction
from django.db.models import Q
from django.shortcuts import render, redirect, get_object_or_404

from .models import SupplyProduct, SupplyRequest
from .forms import SupplyProductForm, SupplyRequestForm


# ==========================================
# 1. BROWSE SUPPLIER PRODUCTS
# ==========================================

def supply_list(request):

    items = SupplyProduct.objects.select_related(
        'supplier'
    ).filter(
        is_available=True,
        stock__gt=0
    ).order_by('-created_at')

    q = request.GET.get('q', '').strip()
    category = request.GET.get('category', '').strip()

    if q:
        items = items.filter(
            Q(name__icontains=q) |
            Q(description__icontains=q)
        )

    if category:
        items = items.filter(category=category)

    context = {
        'items': items,
        'q': q,
        'categories': SupplyProduct.CATEGORY_CHOICES,
        'selected_category': category,
    }

    return render(request, 'suppliers/list.html', context)


# ==========================================
# 2. MY SUPPLIER LISTINGS
# ==========================================

@login_required
def my_supplies(request):

    profile = getattr(request.user, 'profile', None)

    if not profile or profile.role != 'supplier':
        messages.error(request, 'Only suppliers can access this page.')
        return redirect('dashboard')

    items = SupplyProduct.objects.filter(
        supplier=request.user
    ).order_by('-created_at')

    return render(
        request,
        'suppliers/mine.html',
        {'items': items}
    )


# ==========================================
# 3. ADD SUPPLIER PRODUCT
# ==========================================

@login_required
def add_supply(request):

    profile = getattr(request.user, 'profile', None)

    if not profile or profile.role != 'supplier':
        messages.error(request, 'Only suppliers can add products.')
        return redirect('dashboard')

    form = SupplyProductForm(
        request.POST or None,
        request.FILES or None
    )

    if request.method == 'POST' and form.is_valid():

        item = form.save(commit=False)
        item.supplier = request.user
        item.save()

        messages.success(request, 'Supply listing published successfully.')
        return redirect('my_supplies')

    return render(
        request,
        'suppliers/form.html',
        {'form': form}
    )


# ==========================================
# 4. EDIT SUPPLIER PRODUCT
# ==========================================

@login_required
def edit_supply(request, pk):

    profile = getattr(request.user, 'profile', None)

    if not profile or profile.role != 'supplier':
        messages.error(request, 'Only suppliers can edit listings.')
        return redirect('dashboard')

    item = get_object_or_404(
        SupplyProduct,
        pk=pk,
        supplier=request.user
    )

    form = SupplyProductForm(
        request.POST or None,
        request.FILES or None,
        instance=item
    )

    if request.method == 'POST' and form.is_valid():

        form.save()

        messages.success(request, 'Supply listing updated successfully.')
        return redirect('my_supplies')

    return render(
        request,
        'suppliers/form.html',
        {'form': form, 'item': item}
    )


# ==========================================
# 5. DELETE SUPPLIER PRODUCT
# ==========================================

@login_required
def delete_supply(request, pk):

    profile = getattr(request.user, 'profile', None)

    if not profile or profile.role != 'supplier':
        messages.error(request, 'Only suppliers can delete listings.')
        return redirect('dashboard')

    item = get_object_or_404(
        SupplyProduct,
        pk=pk,
        supplier=request.user
    )

    if request.method == 'POST':
        item.delete()
        messages.success(request, 'Supply listing deleted successfully.')

    return redirect('my_supplies')


# ==========================================
# 6. FARMER REQUESTS A SUPPLY
# ==========================================

@login_required
def request_supply(request, pk):

    profile = getattr(request.user, 'profile', None)

    if not profile or profile.role != 'farmer':
        messages.error(request, 'Only farmers can request supplies.')
        return redirect('dashboard')

    product = get_object_or_404(
        SupplyProduct,
        pk=pk,
        is_available=True
    )

    if product.stock <= 0:
        messages.error(request, 'This product is currently out of stock.')
        return redirect('supply_list')

    form = SupplyRequestForm(
        request.POST or None
    )

    if request.method == 'POST' and form.is_valid():

        quantity = form.cleaned_data['quantity']

        # Check current stock before creating request
        product.refresh_from_db()

        if not product.is_available or quantity > product.stock:
            messages.error(
                request,
                f'Only {product.stock} {product.unit} currently available.'
            )

        else:
            supply_request = form.save(commit=False)
            supply_request.product = product
            supply_request.farmer = request.user
            supply_request.save()

            messages.success(
                request,
                'Your supply request has been sent to the supplier.'
            )

            return redirect('my_supply_requests')

    return render(
        request,
        'suppliers/request_form.html',
        {
            'form': form,
            'product': product,
        }
    )


# ==========================================
# 7. FARMER VIEWS OWN SUPPLY REQUESTS
# ==========================================

@login_required
def my_supply_requests(request):

    profile = getattr(request.user, 'profile', None)

    if not profile or profile.role != 'farmer':
        messages.error(request, 'Only farmers can view their supply requests.')
        return redirect('dashboard')

    requests = SupplyRequest.objects.select_related(
        'product',
        'product__supplier'
    ).filter(
        farmer=request.user
    ).order_by('-created_at')

    return render(
        request,
        'suppliers/my_requests.html',
        {'requests': requests}
    )


# ==========================================
# 8. SUPPLIER RECEIVES INCOMING REQUESTS
# ==========================================

@login_required
def incoming_supply_requests(request):

    profile = getattr(request.user, 'profile', None)

    if not profile or profile.role != 'supplier':
        messages.error(request, 'Only suppliers can view incoming requests.')
        return redirect('dashboard')

    requests = SupplyRequest.objects.select_related(
        'farmer',
        'product'
    ).filter(
        product__supplier=request.user
    ).order_by('-created_at')

    return render(
        request,
        'suppliers/incoming_requests.html',
        {'requests': requests}
    )


# ==========================================
# 9. SUPPLIER ACCEPTS OR REJECTS REQUEST
# ==========================================

@login_required
def update_supply_request_status(request, pk):

    profile = getattr(request.user, 'profile', None)

    if not profile or profile.role != 'supplier':
        messages.error(request, 'Only suppliers can update requests.')
        return redirect('dashboard')

    if request.method != 'POST':
        return redirect('incoming_supply_requests')

    action = request.POST.get('action')

    if action not in ['accept', 'reject']:
        messages.error(request, 'Invalid request action.')
        return redirect('incoming_supply_requests')

    with transaction.atomic():

        supply_request = get_object_or_404(
            SupplyRequest.objects.select_for_update().select_related('product'),
            pk=pk,
            product__supplier=request.user
        )

        if supply_request.status != 'pending':

            messages.warning(
                request,
                'This request has already been processed.'
            )

        elif action == 'reject':

            supply_request.status = 'rejected'
            supply_request.save(update_fields=['status', 'updated_at'])

            messages.success(request, 'Supply request rejected.')

        else:

            # Lock the product to prevent simultaneous stock deductions
            product = SupplyProduct.objects.select_for_update().get(
                pk=supply_request.product_id
            )

            if not product.is_available or product.stock < supply_request.quantity:

                messages.error(
                    request,
                    'Not enough available stock to accept this request.'
                )

            else:

                product.stock -= supply_request.quantity

                if product.stock == 0:
                    product.is_available = False

                product.save(update_fields=['stock', 'is_available'])

                supply_request.status = 'accepted'
                supply_request.save(
                    update_fields=['status', 'updated_at']
                )

                messages.success(
                    request,
                    'Request accepted and stock updated successfully.'
                )

    return redirect('incoming_supply_requests')
