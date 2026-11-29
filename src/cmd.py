import datetime, pick
from src.sak import *
from src.tools import clearTheTerminal

def opprettEinNySakCmd():
    title = input("Title på saken: ")
    beskrivelse = input("Beskriv saken: ")
    # på prioritetsvalg er [1] indexen og [0] selve valget
    prioritetsvalg = pick.pick(['1', '2', '3', '4', '5'], 'Velg prioritetsnivå fra 1(notering) til 5(kritisk): ')

    Saksliste.append(sak(prioritetsvalg[1] + 1, title, beskrivelse, datetime.date.today()))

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
        saktitle = [sakobj.title for sakobj in Saksliste]
        sakvalg = pick.pick(saktitle, 'hvilken sak vil du se')
        sak = sakvalg[1]

    try:
        sak = int(sak)
    except ValueError:
        return "!THE INDEX OF A CASE MUST BE AN INTEGER!"

    return Saksliste[sak].PressenterSaken()