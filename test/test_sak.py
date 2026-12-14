import datetime, pytest
from src.sak import sak, tilgangsSak
import src.sak as sak_module


@pytest.mark.parametrize("prioritet, title, beskrivelse, opprettstid, innmelderID, status, solution, resultat", [
    #                                           time: year, month, day, hour, minute, second
    (1, "Bannan", "Bannan er ein bannan", datetime.datetime(2020, 11, 6), 0, 2, "Bannanen er ikke bannan lenger", "Bannan\n\ntype: standard\ninnmelder: Jacob\nstatus: pågåande\nåpnet: 2020-11-06\nprioritet: 1\n\nBannan er ein bannan\n"),
    (2, "Bannan", "Bannan er ein bannan", datetime.datetime(2016, 5, 25), 1, 2, "Bannanen er ikke bannan lenger", "Bannan\n\ntype: standard\ninnmelder: Filip\nstatus: pågåande\nåpnet: 2016-05-25\nprioritet: 2\n\nBannan er ein bannan\n"),
    (3, "Bannan", "Bannan er ein bannan", datetime.datetime(1875, 9, 2), 2, 2, "Bannanen er ikke bannan lenger", "Bannan\n\ntype: standard\ninnmelder: Jan Olav\nstatus: pågåande\nåpnet: 1875-09-02\nprioritet: 3\n\nBannan er ein bannan\n"),
    (4, "Bannan", "Bannan er ein bannan", datetime.datetime(2030, 6, 9), 3, 2, "Bannanen er ikke bannan lenger", "Bannan\n\ntype: standard\ninnmelder: !INNMELDER WITH ID #3 DUES NOT EXIST!\nstatus: pågåande\nåpnet: 2030-06-09\nprioritet: 4\n\nBannan er ein bannan\n"),
    (5, "Bannan", "Bannan er ein bannan", datetime.datetime(1999, 9, 9), 873, 2, "Bannanen er ikke bannan lenger", "Bannan\n\ntype: standard\ninnmelder: !INNMELDER WITH ID #873 DUES NOT EXIST!\nstatus: pågåande\nåpnet: 1999-09-09\nprioritet: 5\n\nBannan er ein bannan\n"),
])
def test_om_sak_klasse_pressenteres_rikdig(prioritet, title, beskrivelse, opprettstid, innmelderID, status, solution, resultat, monkeypatch):
    monkeypatch.setattr(sak_module, "InnmelderListe", {
        0: "Jacob",
        1: "Filip",
        2: "Jan Olav",
    })
    testSak = sak(prioritet, title, beskrivelse, opprettstid, innmelderID, status, solution)
    assert testSak.PressenterSaken() == resultat


@pytest.mark.parametrize("prioritet, title, beskrivelse, opprettstid, innmelderID, status, solution, tilgangsbrukar, tilgangsobjekt, godkjenner, godkjent, resultat", [
    #                                           time: year, month, day, hour, minute, second
    (1, "Bannan", "Bannan er ein bannan", datetime.datetime(2020, 11, 6), 0, 2, "Bannanen er ikke bannan lenger", "Fred", "Bannan", "", None, "Bannan\n\ntype: tilgangs sak\ninnmelder: Jacob\nstatus: pågåande\nåpnet: 2020-11-06\nprioritet: 1\n\nbruker: Fred\ntilgang: Bannan\n\nBannan er ein bannan\n"),
    (2, "Bannan", "Bannan er ein bannan", datetime.datetime(2016, 5, 25), 1, 2, "Bannanen er ikke bannan lenger", "Bob" ,"Bannan", "", None, "Bannan\n\ntype: tilgangs sak\ninnmelder: Filip\nstatus: pågåande\nåpnet: 2016-05-25\nprioritet: 2\n\nbruker: Bob\ntilgang: Bannan\n\nBannan er ein bannan\n"),
])
def test_om_tilgangsSak_klasse_pressenteres_rikdig(prioritet, title, beskrivelse, opprettstid, innmelderID, status, solution, tilgangsbrukar, tilgangsobjekt, godkjenner, godkjent, resultat, monkeypatch):
    monkeypatch.setattr(sak_module, "InnmelderListe", {
        0: "Jacob",
        1: "Filip",
        2: "Jan Olav",
    })
    testSak = tilgangsSak(prioritet, title, beskrivelse, opprettstid, innmelderID, status, solution, tilgangsbrukar, tilgangsobjekt, godkjenner, godkjent)
    assert testSak.PressenterSaken() == resultat