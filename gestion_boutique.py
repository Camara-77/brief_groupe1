import mysql.connector
from mysql.connector import Error

# =========================
# CONNEXION BASE DE DONNÉES
# =========================
try:
    conn = mysql.connector.connect(
        host='localhost',
        user='root',
        password='Aissatou',
        database='gestion_stock'
    )
    cursor = conn.cursor()
    print("Connexion réussie à la base de données.")

except Error as e:
    print("Erreur de connexion MySQL :", e)
    exit()


# =========================
# AUTHENTIFICATION
# =========================
def authentification():
    print("===== AUTHENTIFICATION ADMINISTRATEUR =====")

    email = input("Adresse email : ").strip()
    password = input("Mot de passe : ").strip()

    if email == "" or password == "":
        print("Email et mot de passe obligatoires.")
        return False

    cursor.execute(
        "SELECT role FROM utilisateurs WHERE email=%s AND password=%s",
        (email, password)
    )

    user = cursor.fetchone()

    if user and user[0] == 'ADMIN':
        print("Connexion administrateur réussie.")
        return True
    else:
        print("Accès refusé (administrateur uniquement)")
        return False


# =========================
# AJOUTER PRODUIT
# =========================
def ajouter_produit():
    nom = input("Nom du produit : ").strip()
    description = input("Description : ").strip()
    categorie = input("Catégorie : ").strip()

    if nom == "" or categorie == "":
        print("Nom et catégorie obligatoires.")
        return

    try:
        prix = float(input("Prix : "))
        quantite = int(input("Quantité : "))

        if prix < 0 or quantite < 0:
            print("Prix et quantité doivent être positifs.")
            return

    except ValueError:
        print("Erreur : veuillez entrer des nombres valides.")
        return

    requete = """
        INSERT INTO produits (nom, description, categorie, prix, quantite)
        VALUES (%s, %s, %s, %s, %s)
    """
    cursor.execute(requete, (nom, description, categorie, prix, quantite))
    conn.commit()

    print("Produit ajouté avec succès.")


# =========================
# LISTER PRODUITS
# =========================
def lister_produits():
    cursor.execute("SELECT * FROM produits")
    produits = cursor.fetchall()

    print("\n--- INVENTAIRE ---")
    for p in produits:
        print(f"ID:{p[0]} | {p[1]} | {p[3]} | {p[4]} FCFA | Stock:{p[5]}")


# =========================
# MODIFIER QUANTITÉ
# =========================
def modifier_quantite():
    try:
        id_produit = int(input("ID du produit : "))
        nouvelle_quantite = int(input("Nouvelle quantité : "))

        if nouvelle_quantite < 0:
            print("La quantité ne peut pas être négative.")
            return

    except ValueError:
        print("Veuillez entrer un nombre valide.")
        return

    requete = "UPDATE produits SET quantite = %s WHERE id = %s"
    cursor.execute(requete, (nouvelle_quantite, id_produit))
    conn.commit()

    print("Quantité mise à jour.")


# =========================
# SUPPRIMER PRODUIT
# =========================
def supprimer_produit():
    try:
        id_produit = int(input("ID du produit à supprimer : "))
    except ValueError:
        print("ID invalide.")
        return

    requete = "DELETE FROM produits WHERE id = %s"
    cursor.execute(requete, (id_produit,))
    conn.commit()

    print("Produit supprimé.")


# =========================
# PRODUIT LE PLUS CHER
# =========================
def produit_plus_cher():
    cursor.execute(
        "SELECT nom, prix FROM produits ORDER BY prix DESC LIMIT 1"
    )
    produit = cursor.fetchone()

    if produit:
        print(f"Produit le plus cher : {produit[0]} ({produit[1]} FCFA)")
    else:
        print("Aucun produit trouvé.")


# =========================
# VALEUR TOTALE STOCK
# =========================
def valeur_totale_stock():
    cursor.execute(
        "SELECT SUM(prix * quantite) FROM produits"
    )
    total = cursor.fetchone()[0]

    if total:
        print(f"Valeur totale du stock : {total} FCFA")
    else:
        print("Stock vide.")


# =========================
# PRODUITS PAR CATÉGORIE
# =========================
def produits_par_categorie():
    cursor.execute(
        "SELECT categorie, COUNT(*) FROM produits GROUP BY categorie"
    )
    resultats = cursor.fetchall()

    print("\nProduits par catégorie :")
    for r in resultats:
        print(f"{r[0]} : {r[1]} produit(s)")


# =========================
# DASHBOARD
# =========================
def dashboard():
    print("\n--- DASHBOARD ---")
    produit_plus_cher()
    valeur_totale_stock()
    produits_par_categorie()


# =========================
# MENU
# =========================
def menu():
    while True:
        print("\n===== GESTION DE BOUTIQUE =====")
        print("1. Ajouter un produit")
        print("2. Lister les produits")
        print("3. Modifier la quantité")
        print("4. Supprimer un produit")
        print("5. Dashboard")
        print("0. Quitter")

        choix = input("Votre choix : ")

        if choix == "1":
            ajouter_produit()
        elif choix == "2":
            lister_produits()
        elif choix == "3":
            modifier_quantite()
        elif choix == "4":
            supprimer_produit()
        elif choix == "5":
            dashboard()
        elif choix == "0":
            print("Au revoir.")
            break
        else:
            print("Choix invalide.")


# =========================
# LANCEMENT PROGRAMME
# =========================
if authentification():
    menu()
else:
    print("Accès refusé")
