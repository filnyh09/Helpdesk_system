def clearTheTerminal():
    # Source - https://stackoverflow.com/a/50560686
    # Posted by Denis Rasulev, modified by community. See post 'Timeline' for change history
    # Retrieved 2026-11-29, License - CC BY-SA 4.0
    print("\033[H\033[J", end="")