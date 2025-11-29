
import mysql.connector
from mysql.connector import Error
from models import Produit, Client

CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "",
    "database": "boutique"
}

def get_connection():
    try:
        return mysql.connector.connect(**CONFIG)
    except Error as e:
        print("Erreur de connexion MySQL :", e)
        return None

def create_tables():
    conn = get_connection()
    if conn:
        cursor = conn.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS produit (
                id INT AUTO_INCREMENT PRIMARY KEY,
                nom VARCHAR(255) NOT NULL,
                prix FLOAT NOT NULL
            )
        """)
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS client (
                id INT AUTO_INCREMENT PRIMARY KEY,
                nom VARCHAR(255) NOT NULL,
                email VARCHAR(255) UNIQUE NOT NULL
            )
        """)
        conn.commit()
        cursor.close()
        conn.close()

def ajouter_produit(produit: Produit):
    conn = get_connection()
    if conn:
        cursor = conn.cursor()
        cursor.execute("INSERT INTO produit (nom, prix) VALUES (%s, %s)", (produit.nom, produit.prix))
        conn.commit()
        cursor.close()
        conn.close()

def lister_produits():
    conn = get_connection()
    produits = []
    if conn:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM produit")
        rows = cursor.fetchall()
        produits = [Produit(id=row[0], nom=row[1], prix=row[2]) for row in rows]
        cursor.close()
        conn.close()
    return produits

def ajouter_client(client: Client):
    conn = get_connection()
    if conn:
        cursor = conn.cursor()
        cursor.execute("INSERT INTO client (nom, email) VALUES (%s, %s)", (client.nom, client.email))
        conn.commit()
        cursor.close()
        conn.close()

def lister_clients():
    conn = get_connection()
    clients = []
    if conn:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM client")
        rows = cursor.fetchall()
        clients = [Client(id=row[0], nom=row[1], email=row[2]) for row in rows]
        cursor.close()
        conn.close()
    return clients

def rechercher_client_par_email(email):
    conn = get_connection()
    if conn:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM client WHERE email=%s", (email,))
        row = cursor.fetchone()
        cursor.close()
        conn.close()
        if row:
            return Client(id=row[0], nom=row[1], email=row[2])
    return None

def modifier_prix_produit(id, nouveau_prix):
    conn = get_connection()
    if conn:
        cursor = conn.cursor()
        cursor.execute("UPDATE produit SET prix=%s WHERE id=%s", (nouveau_prix, id))
        conn.commit()
        cursor.close()
        conn.close()
