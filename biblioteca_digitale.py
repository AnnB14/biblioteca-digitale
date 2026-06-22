# PROGETTO: BIBLIOTECA DIGITALE

# PARTE 1 - VARIABILI E TIPI DI DATI

titolo = "Il Signore degli Anelli"   
copie_disponibili = 5                
prezzo_medio = 19.99                 
disponibile = True                   

print("Titolo:", titolo, "-", type(titolo))
print("Copie disponibili:", copie_disponibili, "-", type(copie_disponibili))
print("Prezzo medio:", prezzo_medio, "-", type(prezzo_medio))
print("Disponibile:", disponibile, "-", type(disponibile))

# PARTE 2 - STRUTTURE DATI

# creazione di una lista 

# Lista

lista_libri = [
    "Il Signore degli Anelli",
    "Harry Potter",
    "1984",
    "Il Piccolo Principe",
    "Orgoglio e Pregiudizio"
]

# Dizionario

copie_libri = {
    "Il Signore degli Anelli": 5,
    "Harry Potter": 3,
    "1984": 2,
    "Il Piccolo Principe": 4,
    "Orgoglio e Pregiudizio": 1
}

# Set

utenti_registrati = {
    "Anna",
    "Marco",
    "Giulia",
    "Luca"
}

print("Lista libri:", lista_libri)

print("Copie disponibili:", copie_libri)

print("utenti_registrati:", utenti_registrati)

# PARTE 3 - CLASSI E OOP
#1 Creare una classe libro con attributi

class Libro:

    def __init__(self, titolo, autore, anno, copie_disponibili):

        self.titolo = titolo
        self.autore = autore
        self.anno = anno
        self.copie_disponibili = copie_disponibili

    def info(self):

        return f"{self.titolo} - {self.autore} ({self.anno}) - Copie: {self.copie_disponibili}"

Libro1 = Libro(
    "Harry Potter",
    "J.K. Rowling",
    1997,
    3
)

print("Libro1:", "titolo:", Libro1.titolo, "- autore:", Libro1.autore, "- anno:", Libro1.anno, "- copie:", Libro1.copie_disponibili)

#aggiungere metodo info()

class Utente:

    def __init__(self, nome, eta, id_utente):

        self.nome = nome
        self.eta = eta
        self.id_utente = id_utente

    def scheda(self):

        return f"{self.nome} - Età: {self.eta} - ID: {self.id_utente}"
    
utente1 = Utente("Anna", 30, 1)

print("utente1:", utente1.scheda())

#creare una classe prestito  che colleghi un utente a un libro.

class Prestito:

    def __init__(self, utente, libro, giorni):

        self.utente = utente
        self.libro = libro
        self.giorni = giorni
        

    def dettaglio(self):

        return f"{self.utente.nome} ha preso in prestito {self.libro.titolo} per {self.giorni} giorni."

prestito1 = Prestito (
    utente1,
    Libro1,
    15,
)

print(prestito1.dettaglio())

def presta_libro(utente, libro, giorni):

    if libro.copie_disponibili > 0:

        libro.copie_disponibili = libro.copie_disponibili - 1

        prestito1 = Prestito(utente, libro, giorni)

        print(f"Le copie rimanenti sono: {libro.copie_disponibili}")

        return prestito1

    else:

        print("Libro non disponibile")
        return None
        
prestito1 = presta_libro(utente1, Libro1, 30)

# CREAZIONE LIBRI

Libro1 = Libro("Harry Potter", "J.K. Rowling", 1997, 3)
Libro2 = Libro("1984", "George Orwell", 1949, 2)
Libro3 = Libro("Il Piccolo Principe", "Antoine de Saint-Exupéry", 1943, 4)

libri = [Libro1, Libro2, Libro3]


# CREAZIONE UTENTI

utente1 = Utente("Anna", 30, 1)
utente2 = Utente("Marco", 25, 2)
utente3 = Utente("Giulia", 28, 3)


# FUNZIONE PRESTA_LIBRO

def presta_libro(utente, libro, giorni):

    if libro.copie_disponibili > 0:

        libro.copie_disponibili = libro.copie_disponibili - 1

        prestito = Prestito(utente, libro, giorni)

        return prestito

    else:

        print("Libro non disponibile")
        return None


# SIMULAZIONE 3 PRESTITI

prestito1 = presta_libro(utente1, Libro1, 15)
prestito2 = presta_libro(utente2, Libro2, 30)
prestito3 = presta_libro(utente3, Libro3, 60)


# STAMPA COPIE AGGIORNATE

print("Copie disponibili aggiornate:")

for libro in libri:
    print(libro.info())


# STAMPA DETTAGLI PRESTITI

print("Dettagli prestiti:")

print(prestito1.dettaglio())
print(prestito2.dettaglio())
print(prestito3.dettaglio())