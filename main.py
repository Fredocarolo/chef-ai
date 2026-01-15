from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

# Import des recettes
from recipes_data import recipes

app = FastAPI()

# Autoriser le frontend à accéder au backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # tu peux restreindre plus tard
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Servir les images
app.mount("/static", StaticFiles(directory="static"), name="static")


# ============================
# ROUTES PRINCIPALES
# ============================

@app.get("/")
def home():
    return {"message": "API du SaaS Culinaire — OK"}


@app.get("/recipes")
def get_all_recipes():
    return recipes


@app.get("/recipes/country/{country}")
def get_recipes_by_country(country: str):
    result = [r for r in recipes if r["country"].lower() == country.lower()]
    return result


@app.get("/recipes/type/{type_name}")
def get_recipes_by_type(type_name: str):
    result = [r for r in recipes if r["type"].lower() == type_name.lower()]
    return result


@app.get("/recipes/id/{recipe_id}")
def get_recipe_by_id(recipe_id: int):
    for r in recipes:
        if r["id"] == recipe_id:
            return r
    return {"error": "Recette introuvable"}


# ============================
# ROUTES SPÉCIALES
# ============================

@app.get("/recipes/random")
def random_recipe():
    import random
    return random.choice(recipes)


@app.get("/recipes/with/{ingredient}")
def recipes_with_ingredient(ingredient: str):
    result = [
        r for r in recipes
        if any(ingredient.lower() in ing.lower() for ing in r["ingredients_4p"])
    ]
    return result


@app.post("/recipes/panier")
def panier_vers_recettes(ingredients: list[str]):
    """
    Retourne les recettes réalisables avec les ingrédients fournis.
    Une recette est considérée réalisable si au moins 60% des ingrédients sont présents.
    """
    result = []
    for r in recipes:
        total = len(r["ingredients_4p"])
        matches = sum(1 for ing in r["ingredients_4p"]
                      if any(i.lower() in ing.lower() for i in ingredients))
        if total > 0 and matches / total >= 0.6:
            result.append(r)
    return result


@app.post("/recipes/ia")
def ia_assistant(prompt: str):
    """
    Mock IA — tu pourras remplacer plus tard par une vraie IA.
    """
    return {
        "prompt": prompt,
        "response": "Fonction IA non encore connectée, mais prête à être intégrée."
    }
