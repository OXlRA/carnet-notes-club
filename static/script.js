// Fonction pour récupérer et afficher toutes les notes
function chargerNotes() {
    fetch("/api/notes")
        .then(reponse => reponse.json())
        .then(notes => {
            const liste = document.getElementById("liste-notes");
            liste.innerHTML = "";

            notes.forEach(note => {
                const div = document.createElement("div");
                div.className = "note";
                div.innerHTML = `
                    <h3>${note.titre}</h3>
                    <p>${note.contenu}</p>
                    <button onclick="supprimerNote(${note.id})">Supprimer</button>
                `;
                liste.appendChild(div);
            });
        });
}

// Fonction pour envoyer une nouvelle note au serveur
function ajouterNote(event) {
    event.preventDefault();

    const titre = document.getElementById("titre").value;
    const contenu = document.getElementById("contenu").value;

    fetch("/api/notes", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ titre: titre, contenu: contenu })
    })
    .then(() => {
        document.getElementById("form-note").reset();
        chargerNotes();
    });
}

// Fonction pour supprimer une note
function supprimerNote(id) {
    fetch(`/api/notes/${id}`, { method: "DELETE" })
        .then(() => chargerNotes());
}

// On lance le chargement des notes au démarrage
document.getElementById("form-note").addEventListener("submit", ajouterNote);
chargerNotes();