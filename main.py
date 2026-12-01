from collections import Counter
from datetime import datetime

# CAMSAFE AI - Analyseur de sécurité
# Prototype de cybersécurité défensive

SEUIL_TENTATIVES = 5


def analyser_journal(chemin):
    tentatives = Counter()
    alertes = []

    with open(chemin, "r", encoding="utf-8") as fichier:
        for ligne in fichier:
            if "LOGIN_FAILED" in ligne:
                adresse = ligne.split()[-1]
                tentatives[adresse] += 1

    for adresse, nombre in tentatives.items():
        if nombre >= SEUIL_TENTATIVES:
            alertes.append({
                "adresse": adresse,
                "tentatives": nombre,
                "niveau": "ÉLEVÉ"
            })

    return alertes


def afficher_rapport(alertes):
    print("\n=== RAPPORT CAMSAFE AI ===")
    print("Date :", datetime.now().strftime("%Y-%m-%d %H:%M"))

    if not alertes:
        print("Aucune menace détectée.")
        return

    for alerte in alertes:
        print(
            f"ALERTE : {alerte['adresse']} - "
            f"{alerte['tentatives']} tentatives échouées "
            f"- Risque {alerte['niveau']}"
        )


if __name__ == "__main__":
    alertes = analyser_journal("security.log")
    afficher_rapport(alertes)
