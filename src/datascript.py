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

def saveData():
    print("***preparing saving***", end="\r")
    if InnmelderListe and Saksliste:
        print("***saving***", end="\r")
        with open("Data/data.json", "w") as f:
            json.dump([InnmelderListe, decodeObjListIntoDictList(Saksliste)], f, indent=2)
        print("***successfully saved***")
        
    else:
        print("!EITHER INNMELDERLISTE OR SAKSLISTE IS EMPTY AND CAN THERFORE NOT SAVE!")