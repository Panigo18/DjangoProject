from django.db import models

# Create your models here.
class Categories(models.Model):
    Nom = models.CharField(max_length=200)
    Date_ajout = models.DateTimeField(auto_now=True)
    class Meta :
        ordering = [ '-Date_ajout' ]
    def __str__(self):
            return self.Nom

class Produits(models.Model):
    titre_produit = models.CharField(max_length=200)
    prix = models.FloatField()
    description_produit = models.TextField()
    Categories = models.ForeignKey(Categories,related_name='Categories',on_delete=models.CASCADE)
    image = models.CharField(max_length=5000)
    Date_ajout = models.DateTimeField(auto_now=True)
    class Meta :
        ordering = [ '-Date_ajout' ]
    def __str__(self):
            return self.titre_produit
        
        



      
    

    
