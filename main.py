# ai har bare blit brukt til research og bugfixing.
# ingen kode er blit generert medmindre annet er notert

from src.cmd import *

while True:
    cmd, flexCmd, cmdList, flexCmdList = kjoorTerminal()

    if flexCmd == "newcase":
        opprettEinNySakCmd()

    else:
        print("!NOT VALID A COMMAND!")