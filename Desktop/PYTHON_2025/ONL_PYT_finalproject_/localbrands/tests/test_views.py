import pytest
from django.urls import reverse
from django.contrib.auth.models import User
from localbrands.models import LocalBrands

pytestmark = pytest.mark.django_db

def test_login_success(client):
    user = User.objects.create_user(username='testuser', password='password123')
    url = reverse('login')
    response = client.post(url, {'username': 'testuser', 'password': 'password123'})
    status = response.status_code
    redirect_url = response.url
    assert status == 302
    assert redirect_url == '/'

def test_login_failure(client):
    user = User.objects.create_user(username='testuser', password='password123')
    url = reverse('login')
    data = {'username': 'testuser', 'password': 'wrongpass'}
    response = client.post(url, data)
    status = response.status_code
    page_content = response.content
    assert status == 200
    assert b"Wrong name or password! Try again." in page_content

def test_register_success(client):
    url = reverse('register')
    form_data = {
        'username': 'newuser',
        'password1': 'strongpassword123',
        'password2': 'strongpassword123'
    }
    response = client.post(url, form_data)
    status = response.status_code
    redirect_url = response.url
    user = User.objects.filter(username='newuser').first()
    assert status == 302
    assert redirect_url == reverse('login')
    assert user != None

def test_register_password_mismatch(client):
    url = reverse('register')
    form_data = {
        'username': 'newuser',
        'password1': 'password123',
        'password2': 'password456'
    }
    response = client.post(url, form_data)
    status = response.status_code
    page_content = response.content
    assert status == 200
    assert b'<form' in page_content

def test_brand_list_empty(client):
    url = reverse('brand_list')
    response = client.get(url)
    status = response.status_code
    page_content = response.content
    assert status == 200
    assert b"No brands found" not in page_content

def test_brand_list_with_brands(client):
    user = User.objects.create_user(username='branduser', password='pass123')
    LocalBrands.objects.create(name='BrandA', description='Test', website='http://example.com', user=user)
    url = reverse('brand_list')
    response = client.get(url)
    status = response.status_code
    page_content = response.content
    assert status == 200
    assert b'BrandA' in page_content
