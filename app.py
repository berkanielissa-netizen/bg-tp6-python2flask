#imports de flask (slide 98) : render_template pour retourner un document html (slide 113)
#request pour acceder aux champs du formulaire (slide 132)
#redirect et url_for pour revenir a la page d'accueil apres une action
from flask import Flask, render_template, request, redirect, url_for
#module json pour transformer une liste de dictionnaires en json (slide 33)
import json

#on cree l'application flask (slide 99)
app = Flask(__name__)

#liste de dictionnaires persons (slide 32) avec les attributs nom, prenom, points
persons = [
    {"nom": "nom1", "prenom": "prenom1", "points": 5},
    {"nom": "nom2", "prenom": "prenom2", "points": 10},
    {"nom": "nom3", "prenom": "prenom3", "points": 15},
]

#fonction qui calcule le nombre de lignes et le total des points (slide 41)
def calculer_resume():
    lignes = len(persons)  # len donne le nombre d'elements de la liste (slide 26)
    # list comprehension (slide 40) pour recuperer les points, puis sum pour le total
    points = sum([p["points"] for p in persons])
    # on retourne deux valeurs sous forme de tuple (slide 28)
    return lignes, points


#route "/" : page d'accueil, on lie la route a la fonction avec le decorateur (slides 105-108)
@app.route("/")
def index():
    # on recupere les deux valeurs du tuple (slide 23)
    lignes, points = calculer_resume()
    # on retourne index.html (slide 113) en lui passant les variables pour jinja (slide 126)
    return render_template("index.html", persons=persons, lignes=lignes, points=points)


#route "/formAdd" : affiche le formulaire d'ajout (slides 105-108)
@app.route("/formAdd")
def formAdd():
    return render_template("formAdd.html")


#route "/addPerson" : recoit les donnees du formulaire envoyees avec POST (slide 131)
@app.route("/addPerson", methods=["GET", "POST"])
def addPerson():
    # condition if (slide 35) : on traite seulement si la requete est un POST
    if request.method == "POST":
        # on recupere les champs du formulaire avec request.form (slide 132)
        nom = request.form["nom"].strip()
        prenom = request.form["prenom"].strip()
        points_saisis = request.form["points"]

        # si un champ est vide on reaffiche le formulaire avec une erreur (operateur or : slide 34)
        if nom == "" or prenom == "" or points_saisis == "":
            return render_template("formAdd.html", erreur="Tous les champs sont obligatoires.")

        # les valeurs d'un formulaire arrivent en texte, donc on convertit en entier
        # try/except pour gerer le cas ou ce n'est pas un nombre
        try:
            points_int = int(points_saisis)
        except ValueError:
            return render_template("formAdd.html", erreur="Les points doivent etre un nombre entier.")

        # on ajoute le nouveau dictionnaire a la fin de la liste avec append (slide 27)
        persons.append({"nom": nom, "prenom": prenom, "points": points_int})
        # on retourne a la page d'accueil
        return redirect(url_for("index"))

    # si c'est un GET on affiche juste le formulaire
    return render_template("formAdd.html")


#route "/formDelete" : affiche le formulaire de suppression (slides 105-108)
@app.route("/formDelete")
def formDelete():
    return render_template("formDelete.html")


#route "/deletePerson" : recoit l'id de la ligne a supprimer avec POST (slide 131)
@app.route("/deletePerson", methods=["GET", "POST"])
def deletePerson():
    # condition if (slide 35)
    if request.method == "POST":
        # on recupere le champ id du formulaire (slide 132)
        id_saisi = request.form["id"]

        # conversion en entier, avec gestion de l'erreur si ce n'est pas un nombre
        try:
            numero = int(id_saisi)
        except ValueError:
            return render_template("formDelete.html", erreur="L'ID doit etre un nombre entier.")

        # on verifie que le numero existe avec les operateurs de comparaison (slide 34)
        if numero < 1 or numero > len(persons):
            return render_template("formDelete.html", erreur="Aucune ligne avec ce numero.")

        # le numero affiche commence a 1 mais l'index de la liste commence a 0 (slide 26)
        # pop supprime l'element a cet index
        persons.pop(numero - 1)
        return redirect(url_for("index"))

    return render_template("formDelete.html")


#route "/dataJson" : affiche le contenu du tableau en json (slides 105-108)
@app.route("/dataJson")
def dataJson():
    lignes, points = calculer_resume()
    # json.dumps transforme persons, lignes et points en json (slide 33)
    # ensure_ascii=False pour garder les accents
    donnees = json.dumps({"data": persons, "lignes": lignes, "points": points}, ensure_ascii=False)
    # on passe le json au template (slide 126)
    return render_template("dataJson.html", donnees=donnees)


#point d'entree : on lance le serveur sur le port 5000 (slides 88-91)
if __name__ == "__main__":
    app.run(debug=True)
