Saksliste = []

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
        melding = f"{self.title}\n"
        melding += f"åpnet: {self.dato}\n"
        melding += f"prioritet: {self.prioritet}\n"
        melding += f"{self.beskrivelse}"

        return melding

class tilgangsSak(sak):
    def __init__(self, prioritet, title, beskrivelse, dato, statuser, tilgangsbrukar, tilgangsobjekt):
        super().__init__(prioritet, title, beskrivelse, dato, statuser)

        self.tilgangsbrukar = tilgangsbrukar
        self.tilgangsobjekt = tilgangsobjekt
        self.statuser = statuser
        self.godkjenner = ""
        self.godkjent = None

    def PressenterSaken(self):
        melding = f"{self.title}\n\n"
        melding += f"status: {self.statuser[self.status]}\n"

        if self.godkjent:
            melding += f"Godkjent av: {self.godkjenner}\n"

        melding += f"åpnet: {self.dato}\n"
        melding += f"prioritet: {self.prioritet}\n\n"
        melding += f"{self.beskrivelse}\n"

        return melding