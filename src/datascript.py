import json, datetime
from src.sak import *

def decodeObjListIntoDictList(List):
    bottomList = []
    for Obj in List:
        Dict = {}
        Dict["title"] = Obj.title
        Dict["prioritet"] = Obj.prioritet
        Dict["innmelderID"] = Obj.innmelderID
        Dict["status"] = Obj.status
        Dict["solution"] = Obj.solution
        Dict["beskrivelse"] = Obj.beskrivelse
        Dict["opprettstid"] = Obj.opprettstid.isoformat()

        objType = str(type(Obj).__name__)
        Dict["type"] = objType

        match objType:
            case "sak":
                pass
            case "tilgangsSak":
                Dict["tilgangsbrukar"] = Obj.tilgangsbrukar
                Dict["tilgangsobjekt"] = Obj.tilgangsobjekt
                Dict["godkjenner"] = Obj.godkjenner
                Dict["godkjent"] = Obj.godkjent
            case "skadeSak":
                Dict["utstyr"] = Obj.utstyr
                Dict["skadegrad"] = Obj.skadegrad


        bottomList.append(Dict)

    return bottomList

def saveData(InnmelderListe, Saksliste, nesteInnmelderID):
    print("***preparing saving***", end="\r")
    if InnmelderListe and Saksliste:
        print("***saving***", end="\r")
        with open("Data/data.json", "w") as f:
            json.dump([InnmelderListe, decodeObjListIntoDictList(Saksliste), nesteInnmelderID], f, indent=2)
        print("***successfully saved***")
        
    else:
        print("!EITHER INNMELDERLISTE OR SAKSLISTE IS EMPTY AND CAN THERFORE NOT SAVE!")

# ein ai løsnings eksempel ble brukt i utviklingen av denne metoden
def retreveData():
    """returns [InnmelderListe, Saksliste] from json"""
    InnmelderListe = {}
    Saksliste = []

    with open("Data/data.json", "r", encoding="utf-8") as f:
        data = json.load(f)

    InnmelderListe = data[0]
    saksdata = data[1]
    nyNesteInnmelderID = max(int(data[2]), max((int(key) for key in InnmelderListe), default=-1) + 1
)

    for objDict in saksdata:
        try:
            title = str(objDict["title"])
            prioritet = int(objDict["prioritet"])
            innmelderID = int(objDict["innmelderID"])
            status = int(objDict["status"])
            solution = str(objDict["solution"])
            beskrivelse = str(objDict["beskrivelse"])
            opprettstid = datetime.datetime.fromisoformat(objDict["opprettstid"])
            type = str(objDict["type"])
            
        except ValueError as e:
            raise ValueError("!FAILED TO RETREVE CORECT DATA FROM DICT!") from e

        match type:
            case "sak":
                Saksliste.append(sak(prioritet, title, beskrivelse, opprettstid, innmelderID, status, solution))
            case "tilgangsSak":
                try:
                    tilgangsbrukar = str(objDict["tilgangsbrukar"])
                    tilgangsobjekt = str(objDict["tilgangsobjekt"])
                    godkjenner = str(objDict["godkjenner"])
                    godkjent = objDict["godkjent"]
            
                except ValueError as e:
                    raise ValueError("!FAILED TO RETREVE CORECT DATA FROM DICT!") from e
                
                Saksliste.append(tilgangsSak(prioritet, title, beskrivelse, opprettstid, innmelderID, status, solution, tilgangsbrukar, tilgangsobjekt, godkjenner, godkjent))
            case "skadeSak":
                try:
                    utstyr = str(objDict["utstyr"])
                    skadegrad = int(objDict["skadegrad"])
                            
                except ValueError as e:
                    raise ValueError("!FAILED TO RETREVE CORECT DATA FROM DICT!") from e

                Saksliste.append(skadeSak(prioritet, title, beskrivelse, opprettstid, innmelderID, status, solution, utstyr, skadegrad))
    
    return InnmelderListe, Saksliste, nyNesteInnmelderID