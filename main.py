# ai har bare blit brukt til research og bugfixing.
# ingen kode er blit generert medmindre annet er notert

from src.cmd import *
from src.datascript import *
import src.sak as sak_state

while True:
    cmd, flexCmd, cmdList, flexCmdList = kjoorTerminal()


    if flexCmd == "newcase":
        opprettEinNySakCmd()

    elif flexCmdList[0] == "showcase":
        clearTheTerminal()
        print(presenterSakCmd(cmdList))

    elif flexCmd == "clear":
        clearTheTerminal()

    elif flexCmd == "save":
        saveData(InnmelderListe, Saksliste, sak_state.nesteInnmelderID)

    elif flexCmdList[0] == "checkout":
        try:    
            print(sjekkUtSakCmd(flexCmdList[1]))
        except IndexError:
            print(sjekkUtSakCmd(None))

    elif flexCmdList[0] == "solve":
        try:    
            print(loosSakCmd(flexCmdList[1]))
        except IndexError:
            print(loosSakCmd(None))

    elif flexCmdList[0] == "filter":
        if len(cmdList) > 1:
            print(visSakFraInnmelder(flexCmdList[1]))
        else:
            print(visSakFraInnmelder(None))

    elif flexCmd == "load":
        loadData()
        
    elif flexCmd == "viewopen":
        clearTheTerminal()
        print(visAktiveSaker())


    else:
        print("!NOT VALID A COMMAND!")