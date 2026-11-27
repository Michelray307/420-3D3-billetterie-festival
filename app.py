from flask import Flask, render_template, request
from story1.spectacle import Spectacle
from story1.journee import Journee
from story1.festival import Festival


app = Flask(__name__)

# --- Données de départ ---
# Source de vérité en objets Python (story 1).
festival = Festival(
    nom="Festival Montréal en Fête",
    journees=[
        Journee(
            nom="Vendredi",
            spectacles=[
                Spectacle("Les Étoiles du Nord", "Grande Scène", "19h00", "pop", 5, 45.0),
                Spectacle("DJ Soleil", "Grande Scène", "22h00", "électro", 5, 40.0),
                Spectacle("Trio Harmonie", "Scène Jazz", "18h00", "jazz", 3, 35.0),
            ],
        ),
        Journee(
            nom="Samedi",
            spectacles=[
                Spectacle("Voix du Fleuve", "Grande Scène", "20h00", "folk", 5, 50.0),
                Spectacle("Quatuor Montréal", "Scène Classique", "17h00", "classique", 4, 55.0),
                Spectacle("Rythmes du Monde", "Scène Jazz", "21h00", "world", 3, 38.0),
            ],
        ),
        Journee(
            nom="Dimanche",
            spectacles=[
                Spectacle("Grand Finale", "Grande Scène", "21h00", "pop", 5, 60.0),
                Spectacle("Jazz Fusion Session", "Scène Jazz", "16h00", "jazz", 3, 35.0),
                Spectacle("Acoustic Corner", "Scène Émergence", "14h00", "folk", 2, 25.0),
            ],
        ),
    ]
)


@app.route("/")
def accueil():
    tri = request.args.get("tri", "jour")
    # Construction du programme par jour (par défaut, avant la story 2)
    programme = {j.nom: j.spectacles for j in festival.journees}
    return render_template("accueil.html", festival=festival, programme=programme, tri=tri)


if __name__ == "__main__":
    app.run(debug=True)



