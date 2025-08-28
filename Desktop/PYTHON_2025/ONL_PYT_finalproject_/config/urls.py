"""
URL configuration for config project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from localbrands import views
from django.contrib.auth import views as auth_views


urlpatterns = [
    path('', views.home, name='home'),
    path('admin/', admin.site.urls),
    path('brands/', views.brand_list, name='brand_list'),
    path('brands/<int:id>/', views.brand_detail, name='brand_detail'),
    path('brands/gender/<int:gender_id>/', views.brands_by_gender, name='brands_by_gender'),
    path('brands/category/<int:category_id>/', views.brands_by_category, name='brands_by_category'),
    path('brands/gender/<int:gender_id>/categories/', views.categories_by_gender, name='categories_by_gender'),
    path('origins/<int:origin_id>/', views.brands_by_origin, name='brands_by_origin'),
    path('origins/', views.origin_list, name='origin_list'),
    path('accounts/login/', views.login_view, name='login'),
    path('accounts/logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('accounts/register/', views.register, name='register'),
    path('my-brand/', views.my_brand_edit, name='my_brand_edit'),
    path('brand/edit/', views.edit_brand_profile, name='edit_brand_profile'),

]