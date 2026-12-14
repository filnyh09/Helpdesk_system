# Helpdesk-system

Helpdesk-system er eit enkelt terminalbasert system for å registrere, vise og
handsame IT-hjelpsaker. Data blir lagra lokalt i JSON, så du kan starte
programmet igjen utan å miste sakene og innmeldarane.

Prosjektet er skrive i Python og brukar eit tekstbasert kommandogrensesnitt.
`pick` blir brukt for menyval.

## Kva kan systemet?

- Opprette tre typar saker:
  - **Standard sak** for vanlege problem og forespørsler
  - **Tilgangs sak** for førespurnader om tilgang til system eller ressursar
  - **Skade sak** for skada utstyr
- Registrere ein ny eller eksisterande innmelder
- Velje prioritetsnivå frå 1 (notering) til 5 (kritisk)
- Vise og filtrere saker
- Sjekke ut ei sak for å starte arbeidet
- Registrere ei løysing og merke saka som løyst
- Lagre og laste inn alle saker og innmeldarar

## Sakstypar og status

Alle sakene har ein prioritet, tittel, beskrivelse, opprettingstidspunkt,
innmelder-ID, status og valfri løysing.

I tillegg har dei spesielle sakstypene desse felta:

- `tilgangsSak`: brukar, tilgangsobjekt, godkjennar og godkjenningsstatus
- `skadeSak`: skadd utstyr og skadegrad frå 1 til 5

Sakene kan ha følgjande statusar:

| Statuskode | Status |
| --- | --- |
| `1` | venter |
| `2` | pågåande |
| `3` | løyst |
| `410` | arkivert |
| `404` | sletta |

Prioritetane vert sorterte frå 1 til 5 i oversikta over opne saker.

## Krav

- Python 3.10 eller nyare
- Python-pakken `pick`

Installer avhengigheita frå prosjektmappa:

```bash
python -m pip install pick
```

## Korleis kjøre programmet

Start programmet frå prosjektrota:

```bash
python main.py
```

Terminalen viser eit `>`-prompt. Tast ein kommando og trykk Enter.

## Slik brukar du systemet

### 1. Last inn eksisterande data

Kjør programmet og skriv:

```text
> load
```

Dette les innmeldarar og saker frå `Data/data.json`. Dersom du startar eit
friskt prosjekt, kan du hoppe over dette og opprette nye saker frå botnen av.

### 2. Opprett ei sak

Skriv `newcase` i terminalen:

```text
> newcase
```

Vel først om saka skal vere ei standard sak, tilgangs sak eller skade sak.

Deretter:

1. Vel ein eksisterande innmelder eller skriv inn ein ny.
2. Fyll inn tittel og beskrivelse.
3. Vel prioritet frå 1 til 5.
4. For ei tilgangs sak legg du òg inn brukar og tilgangsobjekt.
5. For ei skade sak legg du inn skadd utstyr og skadegrad.

Etter dette blir saka lagd til i lista med status `venter`.

### 3. Finn og vis ei sak

Vis ei liste over opne eller ventande saker med:

```text
> viewopen
```

Du kan òg finne ei sak interaktivt:

```text
> showcase
```

Vel saka i menyen for å vise heile innhaldet. Dersom du allereie kjenner
liste-ID-en, kan du bruke den direkte:

```text
> showcase 0
```

Her betyr `0` det første elementet i saklista. ID-ar kan endre seg dersom
lista blir redigert eller innlest på nytt, så bruk `viewopen` eller
`showcase` når du er usikker.

### 4. Filtrer saker etter innmelder

Skriv:

```text
> filter
```

Vel ein innmelder i menyen. Programmet viser sakene som er knytte til
denne personen. Du kan òg bruke ein innmelder-ID direkte dersom du kjenner den:

```text
> filter 0
```

### 5. Start arbeidet med ei sak

Vel ei ventande sak interaktivt:

```text
> checkout
```

Du kan òg sjekke ut ei bestemt sak med liste-ID:

```text
> checkout 2
```

Saka får då status `pågåande`. Berre saker med status `venter` kan sjekkast ut.

### 6. Løys ei sak

Vel ei open sak interaktivt:

```text
> solve
```

Eller løys ei bestemt sak direkte:

```text
> solve 2
```

Du får deretter spørsmål om ei løysingsbeskrivelse. Svaret er valfritt; trykk
Enter utan tekst dersom du ikkje vil registrere ei løysing.

### 7. Lagre arbeidet

Skriv:

```text
> save
```

Lagringa oppdaterer `Data/data.json` med innmeldarar, saker, løysingar og neste
innmelder-ID. Programmet lagrar ikkje endringar automatisk, så bruk `save`
etter viktige endringar og før du avsluttar terminalprogrammet.

## Kommandoar

| Kommando | Forklaring |
| --- | --- |
| `newcase` | Opprett ei standard, tilgangs- eller skadesak |
| `showcase` | Vel ei sak frå ei liste og vis detaljane |
| `showcase <id>` | Vis ei sak direkte med sakens liste-ID |
| `viewopen` | Vis alle aktive saker sortert etter prioritet |
| `checkout` | Vel ei ventande sak og sjekk ho ut |
| `checkout <id>` | Sjekk ut ei sak direkte med liste-ID |
| `solve` | Vel ei sak og registrer ei løysing |
| `solve <id>` | Løys ei sak direkte med liste-ID |
| `filter` | Vel ein innmelder og vis sakene hans eller hennar |
| `save` | Lagre innmeldarar og saker i `Data/data.json` |
| `load` | Lade inn data frå `Data/data.json` |
| `clear` | Tøm terminalvisinga |

Liste-ID er nummeret som står etter `ID #` i ei oversikt eller etter `#` i
menylista for `showcase`.

## Typisk arbeidsflyt

1. Start programmet med `python main.py`.
2. Bruk `newcase` for å opprette ei sak.
3. Vel sakstype, innmelder, tittel, beskrivelse og prioritet.
4. Bruk `showcase` eller `viewopen` for å kontrollere sakene.
5. Bruk `checkout <id>` når arbeidet startar.
6. Bruk `solve <id>` og legg inn ei løysing.
7. Bruk `save` for å lagre endringane.

Endringar i minnet blir ikkje lagra automatisk. Kjør `save` før du avsluttar
programmet.

## Prosjektstruktur

```text
Helpdesk_system/
├── main.py             Hovudprogrammet og kommandoløkka
├── src/
│   ├── cmd.py          Kommandohandsaming og terminalgrensesnitt
│   ├── sak.py          Saksklassar og oppretting av saker
│   ├── datascript.py   Lagring og innlesing av JSON-data
│   └── tools.py        Små hjelpefunksjonar, til dømes tøm terminal
├── Data/
│   └── data.json       Lagra innmeldarar og saker
└── test/
    └── test_sak.py     Testar for saksklassane
```

## Korleis koden er bygd opp

- `main.py` les kommandoar i ei evig løkke og sender dei vidare til
  funksjonane i `src/cmd.py`.
- `src/sak.py` inneheld basisklassen `sak` og dei spesialiserte klassane
  `tilgangsSak` og `skadeSak`. Modulen har òg dei globale listene og
  ordbøkene som held programdata i minnet.
- `src/cmd.py` ordnar terminalinndata, menyval, visning, filtrering,
  sjekk ut og løysing av saker.
- `src/datascript.py` konverterer Python-objekt til JSON ved lagring og
  konstruerer dei rette Python-klassane att ved innlesing.
- `src/tools.py` inneheld terminalhjelparar.

Programmet brukar list-indexar som ID-ar for saker. Innmeldarar får nummererte
ID-ar i ein separat ordbok.

## Datalagring

Data blir lagra i `Data/data.json` som ei liste med tre element:

1. Innmeldarar som ID-til-namn-objekt
2. Saker med type og saksspesifikke felt
3. Neste ledige innmelder-ID

Filen blir lese og skriven frå prosjektrota. Lagringsfunksjonen krev at både
innmeldarlista og saklista inneheld data.

## Kjør testar

Prosjektet brukar pytest:

```bash
python -m pytest
```