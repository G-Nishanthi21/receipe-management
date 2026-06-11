
from rest_framework.decorators import api_view
from rest_framework.response import Response

from django.db.models import *
from datetime import date

from .models import *
from .serializers import *



@api_view(["GET"])
def recipe_api(request):

    recipes = Recipe.objects.all()

    serializer = RecipeSerializer(
        recipes,
        many=True
    )

    return Response(
        serializer.data
    )



@api_view(["GET"])
def desserts_recipe(request):

    recipes = Recipe.objects.filter(
        category__name="Desserts"
    )

    serializer = RecipeSerializer(
        recipes,
        many=True
    )

    return Response(
        serializer.data
    )




@api_view(["GET"])
def recipe_title(
    request,
    title
):

    recipe = Recipe.objects.get(
        title=title
    )

    serializer = RecipeSerializer(
        recipe
    )

    return Response(
        serializer.data
    )


@api_view(["GET"])
def created_after(request):

    recipes = Recipe.objects.filter(
        created_on__gt="2026-06-01"
    )

    serializer = RecipeSerializer(
        recipes,
        many=True
    )

    return Response(
        serializer.data
    )



@api_view(["GET"])
def easy_recipe(request):

    recipes = Recipe.objects.filter(
        difficulty="Easy"
    )

    serializer = RecipeSerializer(
        recipes,
        many=True
    )

    return Response(
        serializer.data
    )




@api_view(["GET"])
def chef_exp(request):

    chef = Chef.objects.filter(
        experience__gt=5
    )

    serializer = ChefSerializer(
        chef,
        many=True
    )

    return Response(
        serializer.data
    )




@api_view(["GET"])
def prep_less(request):

    recipes = Recipe.objects.filter(
        prep_time__lt=F(
            "cook_time"
        )
    )

    serializer = RecipeSerializer(
        recipes,
        many=True
    )

    return Response(
        serializer.data
    )




@api_view(["GET"])
def current_month(request):

    data = Category.objects.filter(
        created_on__month=date.today().month
    )

    serializer = CategorySerializer(
        data,
        many=True
    )

    return Response(
        serializer.data
    )