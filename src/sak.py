import datetime, pick

Saksliste = []
InnmelderListe = {}
nesteInnmelderID = 0


def spoorKvenSomMelderSaken():
    global nesteInnmelderID
    innmelderValg = []
    innmelderIDListe = []
    
    for ID, name in InnmelderListe.items():
        innmelderValg.append(name)
        innmelderIDListe.append(ID)
    
    innmelderValg.append("Ny innmelder")
    innmelderIDListe.append(None)
    
    innmelderID = innmelderIDListe[pick.pick(innmelderValg, "hvem er det som melder saken")[1]]

    if innmelderID == None:
        nyInnmelder = input("Ny innmelder: ")
        InnmelderListe[nesteInnmelderID] = nyInnmelder
        innmelderID = nesteInnmelderID
        nesteInnmelderID += 1

    return innmelderID

# hoved/standard sak
class sak:
    def __init__(self, prioritet, title, beskrivelse, opprettstid, innmelderID, status, solution):
        self.prioritet = prioritet
        self.title = title
        self.beskrivelse = beskrivelse
        self.opprettstid = opprettstid
        self.innmelderID = innmelderID
        self.status = status
        self.solution = solution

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

        try:
            melding += f"innmelder: {InnmelderListe[self.innmelderID]}\n"
        except KeyError:
            melding += f"innmelder: !INNMELDER WITH ID #{self.innmelderID} DUES NOT EXIST!\n"
            
        melding += f"status: {self.statuser[self.status]}\n"
        melding += f"åpnet: {self.opprettstid.date()}\n"
        melding += f"prioritet: {self.prioritet}\n\n"
        melding += f"{self.beskrivelse}\n"

        return melding

def opprettEinNyStandarSak():
    innmelderID = spoorKvenSomMelderSaken()
    title = input("Title på saken: ")
    beskrivelse = input("Beskriv saken: ")
    # på prioritetsvalg er [1] indexen og [0] selve valget
    prioritetsvalg = pick.pick(['1', '2', '3', '4', '5'], 'Velg prioritetsnivå fra 1(notering) til 5(kritisk): ')

    Saksliste.append(sak(prioritetsvalg[1]+1, title, beskrivelse, datetime.datetime.now(), innmelderID, 1, ""))

# tilgang relatert sak
class tilgangsSak(sak):
    def __init__(self, prioritet, title, beskrivelse, opprettstid, innmelderID, status, solution, tilgangsbrukar, tilgangsobjekt, godkjenner, godkjent):
        super().__init__(prioritet, title, beskrivelse, opprettstid, innmelderID, status, solution)

        self.tilgangsbrukar = tilgangsbrukar
        self.tilgangsobjekt = tilgangsobjekt
        self.godkjenner = godkjenner
        self.godkjent = godkjent

    def PressenterSaken(self):
        melding = f"{self.title}\n\n"
        melding += "type: tilgangs sak\n"
        
        try:
            melding += f"innmelder: {InnmelderListe[self.innmelderID]}\n"
        except KeyError:
            melding += f"innmelder: !INNMELDER WITH ID #{self.innmelderID} DUES NOT EXIST!\n"
        
        melding += f"status: {self.statuser[self.status]}\n"

        if self.godkjent:
            melding += f"Godkjeningstatus: godkjent av: {self.godkjenner}\n"
        elif self.godkjent != None:
            melding += "Godkjeningstatus: ikke godkjent\n"

        melding += f"åpnet: {self.opprettstid.date()}\n"
        melding += f"prioritet: {self.prioritet}\n\n"
        melding += f"bruker: {self.tilgangsbrukar}\n"
        melding += f"tilgang: {self.tilgangsobjekt}\n\n"
        melding += f"{self.beskrivelse}\n"

        return melding

    def AvgjøreTilgang(self, girTilgang, godkjenner):
        if self.godkjent != None:
            return "!YOU CAN NOT DESIDE ACCESS IF IT IS ALREDY DECIDED!"
        if not [1,2].__contains__(self.status):
            return "!THE SELECTED CASE IS NOT AVALEBLE TO CHANGE!"
        
        try:
            self.godkjent = bool(girTilgang)
        except ValueError:
            return "!ACCESS HAS TO BE TYPE BOOL!"

        try:
            self.godkjenner = str(godkjenner)
        except ValueError:
            return "!THE APPROVERS NAME NEEDS TO BE A STRING!"

        return "Avgjørelse fullført"

def opprettEinNyTilgangsSak():
    innmelderID = spoorKvenSomMelderSaken()
    title = input("Title på saken: ")
    tilgangsbrukar = input("Hvem er det som skal ha tilgang: ")
    tilgangsobject = input("Hva skal de ha tilgang til: ")
    beskrivelse = input("Beskriv saken: ")
    # på prioritetsvalg er [1] indexen og [0] selve valget
    prioritetsvalg = pick.pick(['1', '2', '3', '4', '5'], 'Velg prioritetsnivå fra 1(notering) til 5(kritisk): ')
    
    Saksliste.append(tilgangsSak(prioritetsvalg[1]+1, title, beskrivelse, datetime.datetime.now(), innmelderID, 1, "", tilgangsbrukar, tilgangsobject, "", None))

# sak relatert til skadet utstyr
class skadeSak(sak):
    def __init__(self, prioritet, title, beskrivelse, opprettstid, innmelderID, status, solution, utstyr, skadegrad):
        super().__init__(prioritet, title, beskrivelse, opprettstid, innmelderID, status, solution)

        self.utstyr = utstyr
        self.skadegrad = skadegrad

    def PressenterSaken(self):
        melding = f"{self.title}\n\n"
        melding += "type: skade sak\n"
        
        try:
            melding += f"innmelder: {InnmelderListe[self.innmelderID]}\n"
        except KeyError:
            melding += f"innmelder: !INNMELDER WITH ID #{self.innmelderID} DUES NOT EXIST!\n"
        
        melding += f"status: {self.statuser[self.status]}\n"
        melding += f"åpnet: {self.opprettstid.date()}\n"
        melding += f"utstyr: {self.utstyr}\n"
        melding += f"skadegrad: {self.skadegrad}\n"
        melding += f"prioritet: {self.prioritet}\n\n"
        melding += f"{self.beskrivelse}\n"

        return melding

def opprettEinNySkadeSak():
    innmelderID = spoorKvenSomMelderSaken()
    title = input("Title på saken: ")
    utstyr = input("Hvilke utsyr er skadet: ")
    skadegrad = pick.pick(['1', '2', '3', '4', '5'], 'Velg til hvilke grad det er skadet fra 1(visuel skade) til 5(skrap): ')
    beskrivelse = input("Beskriv saken: ")
    # på prioritetsvalg er [1] indexen og [0] selve valget
    prioritetsvalg = pick.pick(['1', '2', '3', '4', '5'], 'Velg prioritetsnivå fra 1(notering) til 5(kritisk): ')
    
    Saksliste.append(skadeSak(prioritetsvalg[1]+1, title, beskrivelse, datetime.datetime.now(), innmelderID, 1, "", utstyr, skadegrad[1]+1))