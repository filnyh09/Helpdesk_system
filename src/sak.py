import datetime, pick

Saksliste = []

# hoved/standard sak
class sak:
    def __init__(self, prioritet, title, beskrivelse, dato):
        self.prioritet = prioritet
        self.title = title
        self.beskrivelse = beskrivelse
        self.dato = dato
        self.status = 1

        self.statuser = {
            1: "venter",
            2: "pågåande",
            3: "løst",
            410: "arkivert",
            404: "slettet"
        }

    def PressenterSaken(self):
        melding = f"{self.title}\n\n"
        melding += "type: standard\n"
        melding += f"status: {self.statuser[self.status]}\n"
        melding += f"åpnet: {self.dato}\n"
        melding += f"prioritet: {self.prioritet}\n\n"
        melding += f"{self.beskrivelse}\n"

        return melding

def opprettEinNyStandarSak():
    title = input("Title på saken: ")
    beskrivelse = input("Beskriv saken: ")
    # på prioritetsvalg er [1] indexen og [0] selve valget
    prioritetsvalg = pick.pick(['1', '2', '3', '4', '5'], 'Velg prioritetsnivå fra 1(notering) til 5(kritisk): ')

    Saksliste.append(sak(prioritetsvalg[1]+1, title, beskrivelse, datetime.date.today()))

# tilgang relatert sak
class tilgangsSak(sak):
    def __init__(self, prioritet, title, beskrivelse, dato, tilgangsbrukar, tilgangsobjekt):
        super().__init__(prioritet, title, beskrivelse, dato)

        self.tilgangsbrukar = tilgangsbrukar
        self.tilgangsobjekt = tilgangsobjekt
        self.godkjenner = ""
        self.godkjent = None

    def PressenterSaken(self):
        melding = f"{self.title}\n\n"
        melding += "type: tilgangs sak\n"
        melding += f"status: {self.statuser[self.status]}\n"

        if self.godkjent:
            melding += f"Godkjent av: {self.godkjenner}\n"
        elif self.godkjent != None:
            melding += "ikke godkjent\n"

        melding += f"åpnet: {self.dato}\n"
        melding += f"prioritet: {self.prioritet}\n\n"
        melding += f"bruker: {self.tilgangsbrukar}\n"
        melding += f"tilgang: {self.tilgangsobjekt}\n\n"
        melding += f"{self.beskrivelse}\n"

        return melding

def opprettEinNyTilgangsSak():
    title = input("Title på saken: ")
    tilgangsbrukar = input("Hvem er det som skal ha tilgang: ")
    tilgangsobject = input("Hva skal de ha tilgang til: ")
    beskrivelse = input("Beskriv saken: ")
    # på prioritetsvalg er [1] indexen og [0] selve valget
    prioritetsvalg = pick.pick(['1', '2', '3', '4', '5'], 'Velg prioritetsnivå fra 1(notering) til 5(kritisk): ')
    
    Saksliste.append(tilgangsSak(prioritetsvalg[1]+1, title, beskrivelse, datetime.date.today(), tilgangsbrukar, tilgangsobject))