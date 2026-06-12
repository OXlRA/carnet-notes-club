from flask import Flask, jsonify, request
import json
import os

app = Flask(__name__)

FICHIER_NOTES = "notes.json"

# Fonction pour lire les notes depuis le fichier JSON
def lire_notes():
    if not os.path.exists(FICHIER_NOTES):
        return []
    with open(FICHIER_NOTES, "r") as f:
        return json.load(f)

# Fonction pour écrire les notes dans le fichier JSON
def ecrire_notes(notes):
    with open(FICHIER_NOTES, "w") as f:
        json.dump(notes, f, indent=2)

# Route pour récupérer toutes les notes
@app.route("/api/notes", methods=["GET"])
def get_notes():
    notes = lire_notes()
    return jsonify(notes)

# Route pour ajouter une nouvelle note
@app.route("/api/notes", methods=["POST"])
def add_note():
    notes = lire_notes()
    nouvelle_note = request.get_json()

    # On donne un identifiant unique a la nouvelle note
    if notes:
        nouvel_id = max(note["id"] for note in notes) + 1
    else:
        nouvel_id = 1

    nouvelle_note["id"] = nouvel_id
    notes.append(nouvelle_note)
    ecrire_notes(notes)

    return jsonify(nouvelle_note), 201

# Route pour supprimer une note par son id
@app.route("/api/notes/<int:note_id>", methods=["DELETE"])
def delete_note(note_id):
    notes = lire_notes()
    notes = [note for note in notes if note["id"] != note_id]
    ecrire_notes(notes)
    return jsonify({"message": "Note supprimee"}), 200

# Route pour servir la page principale
@app.route("/")
def index():
    return app.send_static_file("index.html")

if __name__ == "__main__":
    app.run(debug=True)