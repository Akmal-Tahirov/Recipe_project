from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.decorators import login_required
from recipes.models import Like, Comment

# Регистрация
def register(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')
    else:
        form = UserCreationForm()
    return render(request, 'accounts/register.html', {'form': form})

# Вход
def login_view(request):
    if request.method == "POST":
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('home')
    else:
        form = AuthenticationForm()
    return render(request, 'accounts/login.html', {'form': form})

# Выход
def logout_view(request):
    logout(request)
    return redirect('home')

# Профиль клиента
@login_required
def profile(request):
    # рецепты, которые пользователь лайкнул
    user_likes = [like.recipe for like in Like.objects.filter(user=request.user)]
    # комментарии пользователя
    user_comments = Comment.objects.filter(user=request.user)

    return render(request, 'accounts/profile.html', {
        'user_likes': user_likes,
        'user_comments': user_comments
    })
