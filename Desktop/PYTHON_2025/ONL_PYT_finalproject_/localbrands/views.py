from django.shortcuts import render, redirect, get_object_or_404
from .models import *
from .forms import LocalBrandForm, BrandEditForm
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login
from django.contrib import messages

def home(request):
    """Show home page."""
    return render(request, 'localbrands/home.html')

def brand_list(request):
    """Display all the brands in the database."""
    brands = LocalBrands.objects.all()
    return render(request, 'localbrands/brand_list.html', {'brands': brands})

def brand_detail(request, id):
    """Display the details of a brand."""
    brand = LocalBrands.objects.get(id=id)
    fabric = brand.fabric.all()
    origin = brand.origin
    category = brand.category.all()
    gender= brand.gender.all()
    return render(request, 'localbrands/brand_detail.html', {
        'brand': brand,
        'fabric': fabric,
        'origin': origin,
        'category': category,
        'gender': gender,
    })

def brands_by_gender(request, gender_id):
    """Display all categories for selected gender, then filter brands by category."""
    gender = Gender.objects.get(id=gender_id)
    brands = gender.localbrands_set.all()
    categories = Category.objects.filter(localbrands__gender=gender).distinct()
    desired_order = ["Clothing", "Bags", "Accessories", "Shoes"]
    categories = sorted(categories, key=lambda c: desired_order.index(c.name) if c.name in desired_order else 999)

    return render(request, 'localbrands/brands_by_gender.html', {
        'gender': gender,
        'brands': brands,
        'categories': categories,
    })


def brands_by_category(request, category_id):
    """Display all brands from selected category, optionally filtered by gender."""
    category = Category.objects.get(id=category_id)
    gender_id = request.GET.get('gender')

    if gender_id:
        brands = category.localbrands_set.filter(gender__id=gender_id).distinct()
    else:
        brands = category.localbrands_set.all()

    return render(request, 'localbrands/brands_by_category.html', {
        'category': category,
        'brands': brands,
        'gender_id': gender_id,
    })



def origin_list(request):
    """Shw all origins."""
    origins = Origin.objects.all()
    return render(request, 'localbrands/origin_list.html', {'origins': origins})

def brands_by_origin(request, origin_id):
    """Show all brands from selected city/state."""
    origin = get_object_or_404(Origin, id=origin_id)
    brands = LocalBrands.objects.filter(origin=origin)
    return render(request, 'localbrands/brands_by_origin.html', {'origin': origin, 'brands': brands})


def categories_by_gender(request, gender_id):
    """Display all categories for a selected gender."""
    gender = Gender.objects.get(id=gender_id)
    categories = Category.objects.all()  # list all categories
    return render(request, 'localbrands/categories_by_gender.html', {'gender': gender,'categories': categories})

@login_required
def my_brand_edit(request):
    """Allow logged-in brand owners to edit their brand."""
    if not hasattr(request.user, 'brand'):
        return render(request, 'localbrands/no_brand.html')

    brand = request.user.brand

    if request.method == 'POST':
        form = BrandEditForm(request.POST, instance=brand)
        if form.is_valid():
            form.save()
            form.save_m2m()
            messages.success(request, 'Brand profile updated!')
            return redirect('my_brand_edit')
    else:
        form = BrandEditForm(instance=brand)
    return render(request, 'localbrands/my_brand_edit.html', {'form': form, 'brand': brand})


@login_required
def edit_brand_profile(request):
    """Allow logged-in brand to edit its profile."""
    brand = request.user.localbrands

    if request.method == "POST":
        form = BrandEditForm(request.POST, instance=brand)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = BrandEditForm(instance=brand)

    return render(request, 'localbrands/edit_brand_profile.html', {'form': form})


def register(request):
    """Register a new user and create a brand profile."""
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            LocalBrands.objects.create(user=user,name=user.username)
            return redirect('login')
    else:
        form = UserCreationForm()
    return render(request, 'registration/register.html', {'form': form})

def login_view(request):
    """Handle user login and show error if credentials are wrong."""
    error_message = None
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('home')
        else:
            error_message = "Wrong name or password! Try again."
    return render(request, 'registration/login.html', {'error_message': error_message})
