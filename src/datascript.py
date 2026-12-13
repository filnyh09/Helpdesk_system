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


        bottomList.append(Dict)

    return bottomList

def saveData():
    with open("Data/data.json", "w") as f:
        json.dump(decodeObjListIntoDictList(Saksliste), f, indent=2)