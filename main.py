# ai har bare blit brukt til research og bugfixing.
# ingen kode er blit generert medmindre annet er notert

from src.cmd import *

while True:
    cmd, flexCmd, cmdList, flexCmdList = kjoorTerminal()


    if flexCmd == "newcase":
        opprettEinNySakCmd()

    elif flexCmdList[0] == "showcase":
        clearTheTerminal()
        print(presenterSakCmd(cmdList))

    elif flexCmd == "clear":
        clearTheTerminal()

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

    elif flexCmd == "viewopen":
        clearTheTerminal()
        print(visAktiveSaker())


    else:
        print("!NOT VALID A COMMAND!")