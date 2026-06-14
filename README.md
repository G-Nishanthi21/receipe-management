🍽️ Recipe Management API

A Django REST Framework API for managing recipes, chefs, and categories — with filtering by difficulty, prep time, date, and more.


🚀 Tech Stack


Backend: Python, Django
API: Django REST Framework (DRF)
Database: SQLite (default)



📁 Project Structure

recipe_project/
├── recipes/
│   ├── models.py        # Recipe, Chef, Category models
│   ├── serializers.py   # DRF serializers
│   ├── views.py         # API views
│   └── urls.py          # URL routing
├── manage.py
└── requirements.txt


⚙️ Setup & Installation

bash# 1. Clone the repository
git clone https://github.com/yourusername/recipe-management-api.git
cd recipe-management-api

# 2. Create virtual environment
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

# 3. Install dependencies
pip install django djangorestframework

# 4. Apply migrations
python manage.py migrate

# 5. Run the server
python manage.py runserver


📌 API Endpoints

MethodEndpointDescriptionGET/api/recipes/Get all recipesGET/api/recipes/desserts/Get only Dessert category recipesGET/api/recipes/title/<title>/Get recipe by titleGET/api/recipes/created-after/Recipes created after June 1, 2026GET/api/recipes/easy/Recipes with Easy difficultyGET/api/recipes/prep-less/Recipes where prep time < cook timeGET/api/chefs/experienced/Chefs with more than 5 years experienceGET/api/categories/current-month/Categories created in the current month


🧪 Sample API Responses

GET /api/recipes/

json[
  {
    "id": 1,
    "title": "Chocolate Lava Cake",
    "category": "Desserts",
    "difficulty": "Easy",
    "prep_time": 15,
    "cook_time": 25,
    "created_on": "2026-06-10"
  }
]

GET /api/chefs/experienced/

json[
  {
    "id": 1,
    "name": "Ravi Kumar",
    "experience": 8
  }
]


🗃️ Models Overview

Recipe

FieldTypeDescriptiontitleCharFieldName of the recipecategoryForeignKeyLinked to CategorydifficultyCharFieldEasy / Medium / Hardprep_timeIntegerFieldPrep time in minutescook_timeIntegerFieldCook time in minutescreated_onDateFieldDate added

Chef

FieldTypeDescriptionnameCharFieldChef's nameexperienceIntegerFieldYears of experience

Category

FieldTypeDescriptionnameCharFieldCategory name (e.g., Desserts)created_onDateFieldDate created


🔍 Key Filtering Logic


prep_less — Uses Django's F() expression to compare two fields: prep_time < cook_time
current_month — Uses date.today().month dynamically — no hardcoded dates
created_after — Filters recipes created after 2026-06-01
chef_exp — Filters chefs with experience > 5



📦 Requirements

django
djangorestframework

Generate requirements.txt:

bashpip freeze > requirements.txt
