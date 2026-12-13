import pick
from src.sak import *
from src.datascript import retreveData
from src.tools import clearTheTerminal

def opprettEinNySakCmd():
    # på prioritetsvalg er [1] indexen og [0] selve valget
    saksValg = pick.pick(["Standard sak", "Tilgangs sak", "Skade sak"], 'hvilke sak vil du raportere?')

    match saksValg[1]:
        case 0:
            opprettEinNyStandarSak()
        case 1:
            opprettEinNyTilgangsSak()
        case 2:
            opprettEinNySkadeSak()

def kjoorTerminal():
    cmd = str(input(">"))
    flexCmd = cmd.strip().lower()

    cmdList = [""]
    cmdIndex = 0
    for cmdChr in cmd:
        if cmdChr != " ":
            cmdList[cmdIndex] += cmdChr
        elif cmdList[cmdIndex] != "":
            cmdIndex += 1
            cmdList.append("")

    flexCmdList = []
    for item in cmdList:
        flexCmdList.append(item.lower())

    return cmd, flexCmd, cmdList, flexCmdList

def presenterSakCmd(saklist):
    if not Saksliste:
        return "!THERE ARE NO AVALEBLE CASES AT THIS TIME!"
    
    try:
        sak = saklist[1]
    except IndexError:
        sak = None

    if sak == None:
        sakvisning = []
        sakvisningId = []
        for sakObjIndex, sakObj in enumerate(Saksliste):
            if not [404, 410].__contains__(sakObj.status):
                sakvisning.append(f"#{sakObjIndex} {sakObj.title} !{sakObj.prioritet}!  {sakObj.opprettstid}")
                sakvisningId.append(sakObjIndex)
        
        sakvalg = pick.pick(sakvisning, 'hvilken sak vil du se')
        sak = sakvisningId[sakvalg[1]]

    try:
        sak = int(sak)
    except ValueError:
        return "!THE INDEX OF A CASE MUST BE AN INTEGER!"

    return Saksliste[sak].PressenterSaken()

def visAktiveSaker():
    utdata = ""
    for i in range(5, 0, -1):
        for sakobjIndex, sakobj in enumerate(Saksliste):
            if  [1, 2].__contains__(sakobj.status) and sakobj.prioritet == i:
                utdata += f"!{sakobj.prioritet}! {sakobj.title}\n"
                utdata += f"type: {type(sakobj).__name__}\n"
                utdata += f"oppretet: {sakobj.opprettstid.strftime("%d.%m.%Y kl.%H:%M")}\n"
                utdata += f"ID #{sakobjIndex}\n\n"

    if utdata == "":
        return "!THERE ARE NO CASES CURENTLY OPEN!"
    else:
        return utdata

def sjekkUtSakCmd(sakID):
    if not Saksliste:
        return "!THE CASE LIST IS CURRENTLY EMPTY!"
    
    sakvisning = []
    sakvisningId = []
    if sakID == None:
        for sakObjIndex, sakObj in enumerate(Saksliste):
            if sakObj.status == 1:
                sakvisning.append(f"#{sakObjIndex} {sakObj.title} !{sakObj.prioritet}!\n{sakObj.opprettstid}")
                sakvisningId.append(sakObjIndex)
        
        sakvalg = pick.pick(sakvisning, 'hvilken sak skal du jobbe med')
        sakID = sakvisningId[sakvalg[1]]

    if Saksliste[sakID].status == 1:
        Saksliste[sakID].status = 2
        return f"Sak #{sakID} {Saksliste[sakID].title} ble vellykket sjekket ut"
    else:
        return "!YOU CAN NOT CHECK OUT THE SELECTED CASE!"

def loosSakCmd(sakID):
    if not Saksliste:
        return "!THE CASE LIST IS CURRENTLY EMPTY!"
    
    sakvisning = []
    sakvisningId = []
    if sakID == None:
        for sakObjIndex, sakObj in enumerate(Saksliste):
            if [1, 2].__contains__(int(sakObj.status)):
                sakvisning.append(f"#{sakObjIndex} {sakObj.title} !{sakObj.prioritet}!\n{sakObj.opprettstid}")
                sakvisningId.append(sakObjIndex)
        
        sakvalg = pick.pick(sakvisning, 'hvilken sak skal har du løst')
        sakID = sakvisningId[sakvalg[1]]

    if [1, 2].__contains__(Saksliste[sakID].status):
        Saksliste[sakID].solution = input("hva var løsningen (valgfri): ")
        if Saksliste[sakID].solution.strip() == "":
            Saksliste[sakID].solution = ""
        Saksliste[sakID].status = 3
        return f"Sak #{sakID} {Saksliste[sakID].title} ble vellykket løst"
    else:
        return "!YOU CAN NOT SOLVE OUT THE SELECTED CASE!"

def visSakFraInnmelder(filter):
    if not Saksliste:
        return "!THE CASELIST IS CURENTLY EMPTY!"

    if filter == None:
        InnmelderVisning = []
        for Innmelder in InnmelderListe.values():
            InnmelderVisning.append(Innmelder)

        filterPick = pick.pick(InnmelderVisning, "kallas innmelder vil du filtrere etter:")
        filter = filterPick[1]

    dato_format = "%d.%m.%Y kl.%H:%M"

    utdata = ""
    for sakID, sakObj in enumerate(Saksliste):
        if filter == sakObj.innmelderID:
                utdata += f"!{sakObj.prioritet}! {sakObj.title}\n"
                utdata += f"type: {type(sakObj).__name__}\n"
                utdata += f"oppretet: {sakObj.opprettstid.strftime(dato_format)}\n"
                utdata += f"ID #{sakID}\n\n\n"

    clearTheTerminal()

    return utdata

def loadData():
    global InnmelderListe, Saksliste
    InnmelderListe, Saksliste = retreveData()