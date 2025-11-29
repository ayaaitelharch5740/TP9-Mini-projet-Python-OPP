
import sqlite3
from models import Produit, Client

DB_FILE = "boutique.db"

def create_tables():
    with sqlite3.connect(DB_FILE) as conn:
        cursor = conn.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS produit (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nom TEXT NOT NULL,
                prix REAL NOT NULL
            )
        """)
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS client (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nom TEXT NOT NULL,
                email TEXT UNIQUE NOT NULL
            )
        """)

def ajouter_produit(produit: Produit):
    with sqlite3.connect(DB_FILE) as conn:
        cursor = conn.cursor()
        cursor.execute("INSERT INTO produit (nom, prix) VALUES (?, ?)", (produit.nom, produit.prix))
        conn.commit()

def lister_produits():
    with sqlite3.connect(DB_FILE) as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM produit")
        rows = cursor.fetchall()
        return [Produit(id=row[0], nom=row[1], prix=row[2]) for row in rows]

def ajouter_client(client: Client):
    with sqlite3.connect(DB_FILE) as conn:
        cursor = conn.cursor()
        cursor.execute("INSERT INTO client (nom, email) VALUES (?, ?)", (client.nom, client.email))
        conn.commit()

def lister_clients():
    with sqlite3.connect(DB_FILE) as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM client")
        rows = cursor.fetchall()
        return [Client(id=row[0], nom=row[1], email=row[2]) for row in rows]

def rechercher_client_par_email(email):
    with sqlite3.connect(DB_FILE) as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM client WHERE email=?", (email,))
        row = cursor.fetchone()
        if row:
            return Client(id=row[0], nom=row[1], email=row[2])
        return None

def modifier_prix_produit(id, nouveau_prix):
    with sqlite3.connect(DB_FILE) as conn:
        cursor = conn.cursor()
        cursor.execute("UPDATE produit SET prix=? WHERE id=?", (nouveau_prix, id))
        conn.commit()
