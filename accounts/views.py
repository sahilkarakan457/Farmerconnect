
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from .forms import RegistrationForm, ProfileUpdateForm
from .models import Profile


# ==========================================
# REGISTER
# ==========================================

def register(request):

    if request.user.is_authenticated:
        return redirect('dashboard')

    if request.method == 'POST':
        form = RegistrationForm(request.POST, request.FILES)

        if form.is_valid():
            profile = form.save()

            login(request, profile.user)

            messages.success(
                request,
                "Welcome to FarmerConnect! Your account is ready."
            )

            return redirect('dashboard')

    else:
        form = RegistrationForm()

    return render(
        request,
        'accounts/register.html',
        {'form': form}
    )


# ==========================================
# ROLE-BASED DASHBOARD
# ==========================================

@login_required
def dashboard(request):

    profile = Profile.objects.filter(
        user=request.user
    ).first()

    if profile is None:
        messages.error(
            request,
            "Your profile could not be found. Please contact the administrator."
        )
        logout(request)
        return redirect('login')

    if profile.role == 'farmer':
        return redirect('farmer_profile')

    elif profile.role == 'industry':
        return redirect('industry_profile')

    elif profile.role == 'supplier':
        return redirect('supplier_dashboard')

    messages.error(request, "Invalid account role.")
    logout(request)
    return redirect('login')


# ==========================================
# FARMER DASHBOARD
# ==========================================

@login_required
def farmer_profile(request):

    profile = get_object_or_404(
        Profile,
        user=request.user
    )

    if profile.role != 'farmer':
        return redirect('dashboard')

    return render(
        request,
        'accounts/farmer_profile.html',
        {'profile': profile}
    )


# ==========================================
# INDUSTRY DASHBOARD
# ==========================================

@login_required
def industry_profile(request):

    profile = get_object_or_404(
        Profile,
        user=request.user
    )

    if profile.role != 'industry':
        return redirect('dashboard')

    return render(
        request,
        'accounts/industry_profile.html',
        {'profile': profile}
    )


# ==========================================
# SUPPLIER DASHBOARD
# ==========================================

@login_required
def supplier_dashboard(request):

    profile = get_object_or_404(
        Profile,
        user=request.user
    )

    if profile.role != 'supplier':
        return redirect('dashboard')

    return render(
        request,
        'accounts/supplier_dashboard.html',
        {'profile': profile}
    )


# ==========================================
# EDIT PROFILE
# ==========================================

@login_required
def edit_profile(request):

    profile = get_object_or_404(
        Profile,
        user=request.user
    )

    if request.method == 'POST':

        form = ProfileUpdateForm(
            request.POST,
            request.FILES,
            instance=profile
        )

        if form.is_valid():

            form.save()

            messages.success(
                request,
                "Your profile has been updated successfully!"
            )

            return redirect('profile')

        else:
            messages.error(
                request,
                "Please correct the errors below."
            )

    else:
        form = ProfileUpdateForm(
            instance=profile
        )

    return render(
        request,
        'accounts/edit_profile.html',
        {
            'form': form,
            'profile': profile
        }
    )


# ==========================================
# MY PROFILE
# ==========================================

@login_required
def profile_view(request):

    profile = get_object_or_404(
        Profile,
        user=request.user
    )

    return render(
        request,
        'accounts/profile.html',
        {'profile': profile}
    )
