from django.contrib import admin
from django.urls import path, include
from . import views

urlpatterns = [
 path('', views.HomepageView.as_view()),

   path('categories/', views.CategoryListView.as_view()),
   path('categories/create/', views.CategoryCreateView.as_view()),
   path('categories/<int:category_id>/', views.CategoryDetailView.as_view()),

   path('recipes/', views.RecipeListView.as_view()),
   path('recipes/mine/', views.MyRecipeListView.as_view()),
   path('recipes/create/', views.RecipeCreateView.as_view()),
   path('recipes/<int:recipe_id>/', views.RecipeDetailView.as_view()),
   path('recipes/<int:recipe_id>/edit/', views.RecipeUpdateView.as_view()),
   path('recipes/<int:recipe_id>/delete/', views.RecipeDeleteView.as_view()),

   path('recipes/<int:recipe_id>/reviews/create/', views.ReviewCreateView.as_view()),
   path('reviews/<int:review_id>/edit/', views.ReviewUpdateView.as_view()),
   path('reviews/<int:review_id>/delete/', views.ReviewDeleteView.as_view()),

   path('auth/sign-up/', views.SignUpView.as_view()),
]
