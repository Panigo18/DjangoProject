from django.contrib import admin
from .models import Categories, Produits

# Register your models here.
class AdminCategories(admin.ModelAdmin):
    list_display = ('Nom', 'Date_ajout')

class AdminProduits(admin.ModelAdmin):
    list_display = ('titre_produit', 'prix','Categories','Date_ajout')

admin.site.register(Categories,AdminCategories)
admin.site.register(Produits,AdminProduits)





