from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin

from .models import Category, Recipe, Review
from .forms import CategoryForm, RecipeForm, ReviewForm



from django.views.generic import CreateView, ListView, DetailView, UpdateView, DeleteView

class HomepageView(ListView):
    model = Recipe
    template_name = 'homepage.html'
    context_object_name = 'recipes'

class CategoryListView(ListView):
    model = Category
    template_name = 'category_list.html'
    context_object_name = 'categories'

class CategoryDetailView(DetailView):
    model = Category
    template_name = 'category_details.html'
    context_object_name = 'category'
    pk_url_kwarg = 'category_id'

class CategoryCreateView(LoginRequiredMixin, CreateView):
    model = Category
    template_name = 'category_form.html'
    form_class = CategoryForm
    success_url = '/categories/'

class RecipeListView(ListView):
    model = Recipe
    template_name = 'recipe_list.html'
    context_object_name = 'recipes'

class MyRecipeListView(LoginRequiredMixin, ListView):
    model = Recipe
    template_name = 'my_recipes.html'
    context_object_name = 'recipes'

    def get_queryset(self):
        return Recipe.objects.filter(created_by=self.request.user)

class RecipeDetailView(DetailView):
    model = Recipe
    template_name = 'recipe_details.html'
    context_object_name = 'recipe'
    pk_url_kwarg = 'recipe_id'

class RecipeCreateView(LoginRequiredMixin, CreateView):
    model = Recipe
    template_name = 'recipe_form.html'
    form_class = RecipeForm

    def form_valid(self, form):
        form.instance.created_by = self.request.user
        return super().form_valid(form)

    def get_success_url(self):
        return f'/recipes/{self.object.id}/'

class RecipeUpdateView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    model = Recipe
    template_name = 'recipe_form.html'
    form_class = RecipeForm
    pk_url_kwarg = 'recipe_id'

    def test_func(self):  # only the owner can edit
        return self.get_object().created_by == self.request.user

    def get_success_url(self):
        return f'/recipes/{self.object.id}/'

class RecipeDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    model = Recipe
    template_name = 'confirm_delete.html'
    success_url = '/recipes/'
    pk_url_kwarg = 'recipe_id'

    def test_func(self):  # only the owner can delete
        return self.get_object().created_by == self.request.user

class ReviewCreateView(LoginRequiredMixin, CreateView):
    model = Review
    template_name = 'review_form.html'
    form_class = ReviewForm

    def form_valid(self, form):
        form.instance.user = self.request.user
        form.instance.recipe = Recipe.objects.get(id=self.kwargs['recipe_id'])
        return super().form_valid(form)

    def get_success_url(self):
        return f'/recipes/{self.object.recipe.id}/'

class ReviewUpdateView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    model = Review
    template_name = 'review_form.html'
    form_class = ReviewForm
    pk_url_kwarg = 'review_id'

    def test_func(self):  # only the author can edit
        return self.get_object().user == self.request.user

    def get_success_url(self):
        return f'/recipes/{self.object.recipe.id}/'

class ReviewDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    model = Review
    template_name = 'confirm_delete.html'
    pk_url_kwarg = 'review_id'

    def test_func(self):  # only the author can delete
        return self.get_object().user == self.request.user

    def get_success_url(self):
        return f'/recipes/{self.object.recipe.id}/'

class SignUpView(CreateView):
    template_name = "registration/signup.html"
    form_class = UserCreationForm
    success_url = "/auth/login/"
