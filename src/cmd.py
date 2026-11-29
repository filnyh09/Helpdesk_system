import datetime, pick
from src.sak import *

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
            cmdList.append(None)

    flexCmdList = []
    for item in cmdList:
        flexCmdList.append(item.lower())

    return cmd, flexCmd, cmdList, flexCmdList