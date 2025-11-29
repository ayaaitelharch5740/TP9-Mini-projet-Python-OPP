
from models import Produit, Client
import sqlite_dao
import mysql_dao

def menu(dao):
    while True:
        print("\n1. Ajouter produit")
        print("2. Lister produits")
        print("3. Ajouter client")
        print("4. Lister clients")
        print("5. Rechercher client par email")
        print("6. Modifier prix produit")
        print("0. Quitter")
        choix = input("Votre choix: ")

        if choix == "1":
            nom = input("Nom du produit: ")
            prix = float(input("Prix: "))
            dao.ajouter_produit(Produit(id=None, nom=nom, prix=prix))
        elif choix == "2":
            for p in dao.lister_produits():
                print(p)
        elif choix == "3":
            nom = input("Nom du client: ")
            email = input("Email: ")
            dao.ajouter_client(Client(id=None, nom=nom, email=email))
        elif choix == "4":
            for c in dao.lister_clients():
                print(c)
        elif choix == "5":
            email = input("Email: ")
            client = dao.rechercher_client_par_email(email)
            if client:
                print(client)
            else:
                print("Client non trouve")
        elif choix == "6":
            id = int(input("ID produit: "))
            prix = float(input("Nouveau prix: "))
            dao.modifier_prix_produit(id, prix)
        elif choix == "0":
            break
        else:
            print("Choix invalide")

if __name__ == "__main__":
    print("Choisir la base de donnees: 1 - SQLite, 2 - MySQL")
    choix_db = input()
    if choix_db == "1":
        sqlite_dao.create_tables()
        menu(sqlite_dao)
    elif choix_db == "2":
        mysql_dao.create_tables()
        menu(mysql_dao)
    else:
        print("Choix invalide")
