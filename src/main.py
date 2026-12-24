print("TEST PYTHON : LE FICHIER EST EXECUTE")
def afficher_entete():
    print("===================================")
    print("       STUDENT MANAGEMENT")
    print("===================================")




def ajouter_etudiant():
    print("\n --- AJOUT D'UN ETUDIANT ---")


    nom = input("Nom: ")
    prenom = input("Prénom: ")
    age = input("Âge: ")
    filiere = input("Filière: ")

    print("\nÉtudiant ajouté avec succès !")
    print("-----------------------------")
    print(f"Nom: {nom}")
    print(f"Prénom: {prenom}")
    print(f"Âge: {age}")
    print(f"Filière: {filiere}")   




def main():
    afficher_entete()
    ajouter_etudiant()


if __name__ == "__main__":
    main()