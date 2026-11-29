from src.cmd import *

while True:
    cmd, flexCmd, cmdList, flexCmdList = kjoorTerminal()

    if flexCmd == "newcase":
        opprettEinNySakCmd()