Saksliste = []

class sak:
    def __init__(self, prioritet, title, beskrivelse, dato):
        self.prioritet = prioritet
        self.title = title
        self.beskrivelse = beskrivelse
        self.dato = dato

    def PressenterSaken(self):
        melding = f"{self.title}\n"
        melding += f"åpnet: {self.dato}\n"
        melding += f"prioritet: {self.prioritet}\n"
        melding += f"{self.beskrivelse}"

        return melding

class tilgangsSak(sak):
    def __init__(self, prioritet, title, beskrivelse, dato, tilgangsbrukar, tilgangsobjekt):
        super().__init__(prioritet, title, beskrivelse, dato)

        self.statuser = {
        1: "venter",
        2: "vurdering pågår",
        3: "avvist",
        4: "godkjent",
        410: "arkivert",
        404: "stletet"
        }

        self.tilgangsbrukar = tilgangsbrukar
        self.tilgangsobjekt = tilgangsobjekt
        self.godkjenner = ""
        self.godkjent = False
        self.status = 1