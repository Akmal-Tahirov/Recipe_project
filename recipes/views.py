from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from .models import Recipe, Like, Comment
from .forms import RecipeForm, CommentForm

# Главная страница
def home(request):
    latest_recipes = Recipe.objects.order_by('-created_at')[:5]
    popular_recipes = Recipe.objects.all()[:5]  # пока условно
    return render(request, 'home.html', {
        'latest_recipes': latest_recipes,
        'popular_recipes': popular_recipes
    })

# Список рецептов
def recipe_list(request):
    recipes = Recipe.objects.all()
    return render(request, 'recipes/list.html', {'recipes': recipes})

# Детальная страница рецепта
def recipe_detail(request, pk):
    recipe = get_object_or_404(Recipe, pk=pk)
    comments = Comment.objects.filter(recipe=recipe)

    if request.method == "POST":
        form = CommentForm(request.POST)
        if form.is_valid():
            Comment.objects.create(
                recipe=recipe,
                user=request.user,
                text=form.cleaned_data['text']
            )
            return redirect('recipe_detail', pk=recipe.pk)
    else:
        form = CommentForm()

    return render(request, 'recipes/detail.html', {
        'recipe': recipe,
        'comments': comments,
        'form': form
    })

# Добавление рецепта (только админ)
@login_required
def recipe_add(request):
    if request.user.role != 'admin':
        return redirect('recipe_list')

    if request.method == "POST":
        form = RecipeForm(request.POST, request.FILES)
        if form.is_valid():
            recipe = form.save(commit=False)
            recipe.created_by = request.user
            recipe.save()
            return redirect('recipe_list')
    else:
        form = RecipeForm()
    return render(request, 'recipes/add.html', {'form': form})

# Редактирование рецепта (только админ)
@login_required
def recipe_edit(request, pk):
    recipe = get_object_or_404(Recipe, pk=pk)
    if request.user.role != 'admin':
        return redirect('recipe_detail', pk=pk)

    if request.method == "POST":
        form = RecipeForm(request.POST, request.FILES, instance=recipe)
        if form.is_valid():
            form.save()
            return redirect('recipe_detail', pk=pk)
    else:
        form = RecipeForm(instance=recipe)
    return render(request, 'recipes/edit.html', {'form': form})

# Удаление рецепта (только админ)
@login_required
def recipe_delete(request, pk):
    recipe = get_object_or_404(Recipe, pk=pk)
    if request.user.role == 'admin':
        recipe.delete()
    return redirect('recipe_list')

# Лайк рецепта
@login_required
def recipe_like(request, pk):
    recipe = get_object_or_404(Recipe, pk=pk)
    Like.objects.get_or_create(recipe=recipe, user=request.user)
    return redirect('recipe_detail', pk=pk)
