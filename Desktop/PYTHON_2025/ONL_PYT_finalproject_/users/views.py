from django.shortcuts import render, redirect
from django.contrib.auth import login
from .forms import UserRegisterForm

def register(request):
    if request.method == 'POST':
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            user = form.save()  # save the new user
            login(request, user)  # log them in automatically
            return redirect('brand_list')  # go to the brands page
    else:
        form = UserRegisterForm()  # empty form if GET request

    return render(request, 'users/register.html', {'form': form})
