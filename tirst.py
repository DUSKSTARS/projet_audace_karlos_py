from tkinter import *
from tkinter import ttk
import pyttsx3
# import face_recognition
# import dlib
# from tkinter import sqlite3

droid = pyttsx3.init()
def recup():
    cadre = Toplevel(window)
    val_nom = str(champ_nom.get())
    aff = Label(cadre, text="NOM: " + val_nom)
    aff.place(x=2, y=2)
    val_prenom = str(champ_prenom.get())
    aff2 = Label(cadre, text="PRENOM: "+val_prenom)
    aff2.place(x=2, y=20)
    val_sexe = str(val.get())
    aff3 = Label(cadre, text="sexe: "+val_sexe)
    aff3.place(x=2, y=80)
    val_date = str(champ_dateN.get())
    aff4 = Label(cadre, text="Date de Naissance: " + val_date)
    aff4.place(x=2, y=120)
    val_lieu = str(champ_lieuN.get())
    aff5 = Label(cadre, text="Lieu de Naissance: "+val_lieu)
    aff5.place(x=2, y=160)
    val_ville = str(champ_villeR.get())
    aff6 = Label(cadre, text="Ville de Residence: "+val_ville)
    aff6.place(x=2, y=200)
    val_quart = str(champ_quartier.get())
    aff7 = Label(cadre, text="Quartier: "+val_quart)
    aff7.place(x=2, y=240)
    val_carre = str(champ_carre.get())
    aff8 = Label(cadre, text="Carre: " + val_carre)
    aff8.place(x=2, y=270)
    val_choix = str(liste_choix.get())
    aff9 = Label(cadre, text="Categorie: "+val_choix)
    aff9.place(x=2, y=300)

    btn = Button(cadre, text='ENREGISTRER', bg='#000', fg='#fff', command=save)
    btn.place(x=2, y=330)

def save():

    #     try:
    #         connexion = sqlite3.connect("projetpy.db")
    #         pointer = connexion.cursor()

    #         # recuperation des donner entrer par l'utilisateur
            
        
            
    #         # insertion donner
            
    #         donner = (pointer.lastrowid, val_nom, val_prenom, val_sexe, val_date, val_lieu, val_ville, val_quart, val_carre, val_choix)
    #         pointer.execute("""CREATE TABLE IF NOT EXISTS 'vendeurs' (
    #         'id'    INTERGER PRIMARY KEY AUTOINCREMENT,
    #         'Nom'   TEXT NOT NULL,
    #         'Prenom'    TEXT NOT NULL,
    #         'Sexe'  TEXT NOT NULL,
    #         'date de naissance' TEXT NOT NULL,
    #         'Lieu de naissance' TEXT NOT NULL,
    #         'ville de residence'    TEXT NOT NULL,
    #         'quartier'  TEXT NOT NULL,
    #         'carre' TEXT NOT NULL,
    #         'Categories de produits'    TEXT NOT NULL,
    #         );""")
    #         pointer.execute("INSERT INTO vendeur VALUES(?,?,?,?,?,?,?,?,?)", donner)
    #         connexion.commit()
    #     except Exception as e:
    #         print("Error", e)
    #         connexion.rollback()
    #     finally:
    #         connexion.close()
    # creation fichier
    val_nom = str(champ_nom.get())
    val_prenom = str(champ_prenom.get())
    val_sexe = str(val.get())
    val_date = str(champ_dateN.get())
    val_lieu = str(champ_lieuN.get())
    val_ville = str(champ_villeR.get())
    val_quart = str(champ_quartier.get())
    val_carre = str(champ_carre.get())
    val_choix = str(liste_choix.get())
    ficher = open(f"Ficher/{val_nom}_{val_prenom}.txt", "a")
    ficher.write(f""" NOM: {val_nom}\n
        PRENOM: {val_prenom}\n
        SEXE: {val_sexe}\n
        DATE DE NAISSANCE: {val_date}\n
        LIEU DE NAISSANCE: {val_lieu}\n
        QUARTIER: {val_quart}\n
        VILLE: {val_ville}\n
        CARRE: {val_carre}\n
        CATEGORIE DE PRODUIT: {val_choix}\n
    """)
    ficher.close()

window = Tk()

window.title("FORMULAIRE D'INSCRIPTION")

fram = Frame(window, bg='#fff')

window.geometry("1098x600")
window.minsize(500, 450)

titre_nom = Label(window, text='NOM',bg='#000', fg='#fff')
titre_nom.pack()
titre_nom.place(x=5, y=30)
champ_nom = Entry(window, width="20", bg='#fff')
champ_nom.pack()
champ_nom.place(x=60, y=30)

titre_prenom = Label(window, text='PRENOM', bg='#000', fg='#fff')
titre_prenom.pack()
titre_prenom.place(x=220, y=30)
champ_prenom = Entry(window, width="20", bg='#fff')
champ_prenom.pack()
champ_prenom.place(x=300, y=30)

titre_sexe = Label(window, text='SEXE: ', bg='#000', fg='#fff')
titre_sexe.pack()
val = StringVar()
btn1 = Radiobutton(window, text="homme", variable=val, val="homme")
btn2 = Radiobutton(window, text="femme", variable=val, val="femme")
btn1.pack()
btn2.pack()

titre_dateN = Label(window, text='date de naissance',bg='#000', fg='#fff')
titre_dateN.pack()
titre_dateN.place(x=5, y=70)
champ_dateN = Entry(window, width="20", bg='#fff')
champ_dateN.pack()
champ_dateN.place(x=120, y=70)

titre_lieuN = Label(window, text='lieu de naissance', bg='#000', fg='#fff')
titre_lieuN.pack()
titre_lieuN.place(x=310, y=70)
champ_lieuN = Entry(window, width="20", bg='#fff')
champ_lieuN.pack()
champ_lieuN.place(x=420, y=70)

titre_villeR = Label(window, text='ville de residence',bg='#000', fg='#fff')
titre_villeR.pack()
titre_villeR.place(x=5, y=130)
champ_villeR = Entry(window, width="20", bg='#fff')
champ_villeR.pack()
champ_villeR.place(x=120, y=130)

titre_quartier = Label(window, text='quartier', bg='#000', fg='#fff')
titre_quartier.pack()
titre_quartier.place(x=310, y=130)
champ_quartier = Entry(window, width="20", bg='#fff')
champ_quartier.pack()
champ_quartier.place(x=420, y=130)

titre_carre = Label(window, text='carre', bg='#000', fg='#fff')
titre_carre.pack()
titre_carre.place(x=310, y=180)
champ_carre = Entry(window, width="20", bg='#fff')
champ_carre.pack()
champ_carre.place(x=420, y=180)

choix_cat = ["categorie des condiments", "categorie des cereales", "categorie des viandes et poissons frais", "categories des tubercules"]
liste_choix = ttk.Combobox(window, values = choix_cat)
liste_choix.current(0)
liste_choix.pack()
liste_choix.place(x=5, y=240)

bouton_entrer = Button(window, text='ENTRER', bg='#000', fg='#fff', command=recup)
bouton_entrer.pack()
bouton_entrer.place(x=100, y=280)

# déclaration de variable pour permettre a la voix d'y accédé
val_nom = str(champ_nom.get())
val_prenom = str(champ_prenom.get())
val_sexe = str(val.get())
val_date = str(champ_dateN.get())
val_lieu = str(champ_lieuN.get())
val_ville = str(champ_villeR.get())
val_quart = str(champ_quartier.get())
val_carre = str(champ_carre.get())
val_choix = str(liste_choix.get())
# la voix parlera ici
droid.say("Ton NOM est")
droid.say(val_nom)
droid.say("ton PRENOM est")
droid.say(val_prenom)
droid.say("tu es de SEXE")
droid.say(val_sexe)
droid.say("ta DATE DE NAISSANCE est")
droid.say(val_date)
droid.say("tu es né a")
droid.say(val_lieu)
droid.say("tu vis dans le QUARTIER")
droid.say(val_quart)
droid.say("dont la ville s'appelle VILLE")
droid.say(val_ville)
droid.say("et la CATEGORIE DE PRODUIT choisi est")
droid.say(val_choix)

window.mainloop()
droid.runAndWait()