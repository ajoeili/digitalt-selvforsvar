# Digitalt selvforsvar

Små, gratis værktøjer, der hjælper almindelige mennesker med at passe på sig selv på nettet,
forklaret på dansk og uden teknisk snak.

**Prøv appen her: https://digitalt-selvforsvar.streamlit.app/**

## Hvad kan appen?

| Side | Hvad den gør                                                                                                                                                                                                                            |
|---|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Forside** | Forklarer, hvad værktøjerne er til, hvornår man skal bruge dem, og hvordan man finder rundt.                                                                                                                                            |
| **Hvad afslører dit billede?** | Viser de skjulte oplysninger i et billede: hvilken telefon det er taget med, hvornår billedet er taget, og præcis hvor (på et kort). Forklarer, hvorfor hver oplysning kan være et problem, og giver en renset kopi uden oplysningerne. |
| **Er dit password lækket?** | Tjekker, om et password findes i kendte datalæk, uden at sende passwordet til nogen.                                                                                                                                                    |

## Hvilket problem løser den?

**Billeder:** Når man tager et billede med sin telefon, gemmer den ofte skjulte oplysninger
(EXIF-metadata) i filen: GPS-koordinater, tidspunkt og telefonmodel. Store sociale medier
fjerner dem normalt, men når billedet sendes som fil, fx på mail, i nogle chat-apps eller til
en køber af en brugt sofa, følger oplysningerne med. Så kan en fremmed se, hvor billedet er
taget, måske i dit hjem.

**Passwords:** Når en virksomhed bliver ramt af et datalæk, havner brugernes passwords nogle
gange på nettet. Kriminelle prøver derefter de samme passwords på andre sider. Bruger man det
samme password flere steder, kan det være et problem.

## Hvad findes i forvejen, og hvad gør denne app anderledes?

Der findes mange værktøjer, der fjerner metadata fra billeder eller tjekker passwords, fx
store værktøjskasser som [passgen.co](https://passgen.co) og selve
[Have I Been Pwned](https://haveibeenpwned.com/Passwords). Denne app er anderledes på tre måder:

1. **Den viser, før den fjerner.** Brugeren ser selv, at billedet afslører et sted på et kort,
   et tidspunkt og en telefon, og får forklaret på almindeligt dansk, hvorfor det er et
   problem. Formålet er at give brugeren en dybere forståelse for hvor problemet ligger, så de ændrer vaner.
2. **Den er lille med vilje.** De store værktøjskasser har mange værktøjer med tekniske navne.
   Denne app har to værktøjer til to almindelige situationer: "Jeg skal sende et billede" og
   "Er mit password sikkert?". Den er lavet til folk, ikke ellers ville bruge denne slags værktøjer, og som ikke ved noget om it-sikkerhed.
3. **Den er open source og kan køres lokalt.** For en app, der handler om privatliv, er det
   vigtigt, at man ikke behøver at stole blindt på den. Alle kan læse koden og se, at intet
   bliver gemt. Den, der vil være helt sikker, kan køre appen på sin egen computer (se
   herunder), så billederne aldrig forlader maskinen.

## Brugertest

Appen er testet af en bruger på 68 år og en bruger på 32 år, begge uden teknisk baggrund. I første test havde den 68-årige brug for
hjælp til at finde rundt og til at forstå, *hvorfor* hun skulle rense sit billede. Brugeren på 32 år havde også svært ved at forstå, 
hvorfor det var et problem med lækkede passwords. 
Det førte til to ændringer:

- en **forside**, der forklarer værktøjerne med eksempler fra hverdagen og som har store knapper
  direkte til hvert værktøj
- en **kort forklaring under hvert fund** på billedsiden, fx at GPS-koordinater kan afsløre
  din adresse

I anden test kunne begge bruge appen uden hjælp.

## Kør appen selv

Kræver [uv](https://docs.astral.sh/uv/getting-started/installation/), som selv henter den
rigtige Python-version (3.12).

```bash
git clone git@github.com:ajoeili/digitalt-selvforsvar.git
cd digitalt-selvforsvar
uv sync
uv run streamlit run app.py
```

Appen åbner i browseren på <http://localhost:8501>. Der skal ikke bruges API-nøgler eller en
`.env`-fil.

Vil du prøve billedsiden uden at bruge dine egne billeder, så upload
`examples/sofa_for_sale.jpg`. Det er et tegnet billede med falske oplysninger (GPS ved
Rådhuspladsen i København). Det kan laves igen med:

```bash
uv run python scripts/create_example_image.py
```

## Sådan er projektet bygget op

```
digitalt-selvforsvar/
├── app.py                       # Startpunkt: sætter siden op og laver menuen
├── pages/
│   ├── home.py                  # Forsiden
│   ├── image_check.py           # "Hvad afslører dit billede?"
│   └── password_check.py        # "Er dit password lækket?"
├── scripts/
│   └── create_example_image.py  # Laver eksempelbilledet med falske metadata
├── examples/
│   └── sofa_for_sale.jpg        # Eksempelbilledet
├── .streamlit/config.toml       # Upload-grænse og ingen brugsstatistik
├── pyproject.toml               # Projektets navn, afhængigheder og ruff-regler
└── uv.lock                      # Præcise versioner af alle pakker
```

## Sådan virker det

### Billeder

1. Billedet åbnes med [Pillow](https://python-pillow.org/). Er filen ikke et billede, er den
   ødelagt eller alt for stor, får brugeren en forståelig fejlbesked i stedet for et crash.
2. Appen læser EXIF-oplysningerne. De ligger i forskellige afsnit (IFD'er): telefonmodellen
   i hovedafsnittet, tidspunktet i Exif-afsnittet og placeringen i GPS-afsnittet.
3. GPS gemmes som grader, minutter og sekunder og omregnes til decimaltal, så placeringen kan
   vises på et kort. Syd og vest bliver negative tal.
4. **Den rensede kopi** laves ved at bygge et helt nyt billede ud fra pixelerne alene, i stedet
   for at slette oplysningerne én for én. Så kan der ikke slippe nogen med, som koden ikke
   kendte til. Billedet roteres først rigtigt, fordi oplysningen om, hvordan billedet skal
   vendes, også ligger i EXIF og forsvinder sammen med resten.

### Passwords (k-anonymitet)

Appen bruger den gratis tjeneste
[Pwned Passwords](https://haveibeenpwned.com/Passwords) fra Have I Been Pwned, men sender
aldrig passwordet til tjenesten:

1. Passwordet laves om til et SHA-1-hash, en envejs-kode, der ikke kan regnes tilbage til
   passwordet.
2. Kun de første 5 tegn af koden sendes til tjenesten.
3. Tjenesten sender alle lækkede koder, der starter med de 5 tegn, tilbage (typisk flere
   hundrede), og appen tjekker selv, om resten af koden er iblandt.

Tjenesten ved derfor aldrig, hvilket password der blev tjekket. Fejl som manglende
internetforbindelse, timeout eller en fejlkode fra tjenesten giver en forståelig besked.

## Privatliv

- **Billeder og passwords gemmes aldrig.** Streamlit holder det uploadede billede i
  hukommelsen og sletter det, når brugeren fjerner det, uploader et nyt eller lukker fanen.
- Den rensede kopi laves i hukommelsen (`io.BytesIO`) og skrives aldrig til disken.
- Der bruges ingen cache og ingen logning af billeder eller passwords.
- Streamlits indsamling af brugsstatistik er slået fra i `.streamlit/config.toml`.
- **Ærligt forbehold:** Når appen kører på nettet, sendes billedet og passwordet over en
  krypteret forbindelse til serveren, hvor appen kører. Kortet hentes fra en korttjeneste,
  som dermed får koordinaterne at vide. Vil man undgå begge dele, kan man køre appen lokalt.

## Teknologier og valg

| Teknologi | Hvorfor |
|---|---|
| **Streamlit** | Giver en brugerflade i browseren skrevet i ren Python. Passer til et værktøj, hvor man uploader eller skriver noget og får et svar. En separat API (fx Flask) ville tilføje en server mere uden at gøre noget bedre for brugeren. |
| **Pillow** | Standardbiblioteket til billeder i Python. Kan både læse EXIF og bygge nye billeder. |
| **httpx** | Moderne HTTP-klient til at kalde Pwned Passwords med timeout og tydelige fejltyper. |
| **hashlib** | Følger med Python og laver SHA-1-hashet. |
| **uv** | Håndterer Python-version, afhængigheder og lock-fil, så projektet kører ens på alle maskiner. Streamlit Community Cloud læser også `uv.lock` direkte. |
| **ruff** | Linting og formatering, så koden følger de samme regler overalt. |
| **Streamlit Community Cloud** | Gratis hosting, så almindelige brugere kan bruge appen i en browser uden at installere noget. |

## Fravalg

- **Ingen phishing-tjekker.** Jeg overvejede en side, der vurderer, om en besked er svindel.
  Jeg valgte den fra, fordi en simpel tjekker vil tage fejl, og et forkert "den ser sikker ud"
  om en rigtig svindelbesked kan skade brugeren mere end ingen tjekker.
- **Få værktøjer.** Appen har bevidst kun to værktøjer, så den er let at forstå for folk uden
  teknisk snilde.

## Begrænsninger og idéer til fremtiden

- **Behandling i browseren:** Det mest privatlivsvenlige ville være at rense billeder og hashe
  passwords direkte i brugerens browser, så intet forlader computeren. Det kan Streamlit ikke,
  da al kode kører på serveren.
- **HEIC-billeder** (iPhones standardformat) understøttes ikke endnu. Når man uploader fra en
  iPhone, bliver billedet dog normalt lavet om til JPG af telefonen.
- **Den rensede kopi gemmes altid som JPG.** Gennemsigtighed i PNG-billeder går derfor tabt.
- **Kun dansk.** Teksterne kunne oversættes, så flere kan bruge appen.

## Udvikling

```bash
uv run ruff check .           # find fejl og dårlige vaner
uv run ruff format .          # formatér koden
uv run ruff format --check .  # tjek, at alt er formateret
```

## Brug af AI

Jeg har brugt Claude.ai som sparringspartner under udviklingen. Brug af AI var tilladt på kurset, og jeg ville gerne lære at bruge det som et værktøj.

AI'en har gjort udviklingen en del hurtigere, især ved at foreslå biblioteker som Pillow og httpx og ved at forklare, hvordan de virker. Jeg har bygget appen i små trin og bedt om en forklaring på hver del, indtil jeg forstod den, og jeg har testet hvert trin selv, før jeg gik videre.

Jeg har selv truffet beslutningerne om, hvad appen skal være. Det gælder fx at fokusere på almindelige brugere frem for at lave en stor værktøjskasse, at fravælge en phishing-tjekker, fordi den kunne give falsk tryghed, og at tilføje en forside og forklaringer efter brugertests. Jeg har også selv rettet formuleringer i appen, fx at skrive "kriminelle" i stedet for "hackere".

Ulempen er, at jeg har skrevet mindre af koden fra bunden, end jeg plejer, og at jeg derfor har skullet bruge ekstra tid på at gå den igennem, så jeg kan forklare hver linje.