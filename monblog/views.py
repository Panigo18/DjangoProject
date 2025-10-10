
from django.shortcuts import render
from datetime import datetime 
from .models import Produits
from django.core.paginator import Paginator



def home(request):
    produits_objet = Produits.objects.all()
    q = request.GET.get('q')
    if q !='' and q is not None:
        produits_objet = Produits.objects.filter(titre_produit__icontains=q)
    paginator = Paginator(produits_objet, 4)
    page = request.GET.get('page')
    produits_objet = paginator.get_page(page)

    Heure = datetime.now().strftime("%H:%M:%S")
    return render(request, "monblog/home.html",{ 
        "Heure":Heure,
        "produits_objet":produits_objet 
         } )

def voir(request, myid):
 produits_objet = Produits.objects.get(id=myid)
 return  render( request, "monblog/Voir.html",{
    "produit":produits_objet
     } )


   
