from django.urls import path
from . import views

urlpatterns = [
    path('api/recipes/', views.recipe_api),
    path('api/desserts/', views.desserts_recipe),
    path('api/title/<str:title>/', views.recipe_title),
    path('api/date/', views.created_after),
    path('api/easy/', views.easy_recipe),
    path('api/chefs/experience/', views.chef_exp),
    path('api/prep-less/', views.prep_less),
    path('api/categories/month/', views.current_month),

]