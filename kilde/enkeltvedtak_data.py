# Oppslag: enkeltvedtak om boligbistand etter boligsosial lov.
# Utkast 9.12.2026, kontrollert mot lovteksten på Lovdata 10.12.2026. [Gule felt] er ikke avklart for Lørenskog ennå.
# Format: [lenketekst](url), linjer som starter med "- " blir punktliste.
import data
import compilo as _c
INT = data.INT

LOV = 'https://lovdata.no/lov/2022-12-20-121'
def P(n): return LOV + '/%C2%A7' + str(n)
SF_VESTLAND = 'https://www.statsforvalteren.no/vestland/folk-og-samfunn/bustadsosialt-arbeid/tildeling-av-kommunale-bustader-skjer-ikkje-etter-den-bustadsosiale-lova/'
R214 = _c.url('2.1.4')

GRUPPER = [
 ('lov', 'Hva loven sier'),
 ('anmodning', 'Når noen ber om hjelp'),
 ('vurdering', 'Vurdering og saksforberedelse'),
 ('vedtak', 'Vedtaket'),
 ('klage', 'Klage'),
 ('praksis', 'Praksis i Lørenskog'),
]

# (gruppe, spørsmål, søkeord, svar-avsnitt, kilde-tekst, kilde-url)
Q = [
('lov', 'Hvilken lov gjelder?', 'boligsosialloven lov om kommunenes ansvar på det boligsosiale feltet',
 ['[Boligsosialloven](%s) (lov om kommunenes ansvar på det boligsosiale feltet) gjelder fra 1. juli 2023. Formålet er å forebygge boligsosiale utfordringer og bidra til at vanskeligstilte på boligmarkedet får bistand til å skaffe seg og beholde en egnet bolig (§ 1).' % LOV,
  'For saksbehandlingen er det særlig disse som gjelder:\n- [§ 4](%s): hvem som er vanskeligstilt\n- [§ 6](%s): plikten til individuelt tilpasset bistand\n- [§ 7](%s): vedtak og klage\n- [§ 9](%s): innhenting av opplysninger' % (P(4), P(6), P(7), P(9))],
 'Boligsosialloven §§ 1, 4, 6, 7 og 9', LOV),
('lov', 'Hvem er vanskeligstilt på boligmarkedet?', 'definisjon vanskeligstilt § 4 ivareta interesser',
 ['Etter [§ 4](%s) er det personer som ikke kan ivareta sine interesser på boligmarkedet, og som derfor trenger bistand til å skaffe eller beholde en egnet bolig.' % P(4),
  'Begge ledd må være oppfylt: personen klarer det ikke selv, og trenger bistand av den grunn. Det er dette kommunen skal ta stilling til når noen ber om hjelp ([§ 7](%s)).' % P(7)],
 'Boligsosialloven §§ 4 og 7', P(4)),
('lov', 'Hvem har rett til bistand i Lørenskog?', 'oppholder seg i kommunen § 3 § 2 institusjon integreringstilskudd lovlig opphold',
 ['Plikten etter § 6 gjelder alle som oppholder seg i kommunen ([§ 3](%s)). Det er oppholdet som teller, ikke botid eller folkeregistrert adresse.' % P(3),
  'Unntak og særregler:\n- Den som er i institusjon eller bolig med heldøgns omsorgstjenester, får bistand fra kommunen de oppholdt seg i før inntaket (§ 3 annet ledd).\n- Den som er bosatt i en kommune som mottar integreringstilskudd for dem, har rett til bistand der. Ved flytting gjelder retten i ny kommune bare hvis flyttingen er avtalt mellom kommunene (§ 3 tredje ledd).\n- Loven gjelder ikke personer uten lovlig opphold, asylsøkere som har eller kan få statlig innkvartering, og utenlandske borgere uten tilknytning til riket ([§ 2](%s)).' % P(2)],
 'Boligsosialloven §§ 2 og 3', P(3)),
('lov', 'Hva er plikten etter § 6?', 'individuelt tilpasset bistand plikt art omfang råd veiledning praktisk bistand',
 ['Kommunen skal gi individuelt tilpasset bistand til vanskeligstilte på boligmarkedet. Kommunen vurderer hvilken bistand som skal gis, og art og omfang skal tilpasses den enkeltes behov. Personen har altså rett til bistand, ikke rett til en bestemt bistand, for eksempel en kommunal bolig.',
  'Loven nevner blant annet:\n- råd og veiledning om økonomi, bomestring, statlige og kommunale tjenestetilbud og andre forhold av betydning for bosituasjonen\n- hjelp til å søke støtte-, låne- og tilskuddsordninger eller kommunalt disponert bolig\n- bistand i en konkret kjøps- eller leieprosess\n- bistand til å forebygge utkastelse',
  'Plikten omfatter også bistand til å skaffe boliger med særlig tilpasning og med hjelpe- og vernetiltak for dem som trenger det på grunn av alder, funksjonsnedsettelser eller andre årsaker.'],
 'Boligsosialloven § 6', P(6)),
('lov', 'Hva er ikke et vedtak etter boligsosialloven?', 'kommunal bolig tildeling retningslinjer',
 ['Tildeling av kommunal bolig skjer ikke etter boligsosialloven, men etter kommunens retningslinjer for tildeling. Søknad om kommunal bolig er et eget spor og erstatter ikke søknad om boligbistand.',
  'Hjelp til å søke kommunal bolig kan derimot være bistand etter § 6.'],
 'Statsforvalteren i Vestland; boligsosialloven § 6 tredje ledd', SF_VESTLAND),

('anmodning', 'Må det komme en skriftlig søknad?', 'søknad muntlig anmodning formkrav',
 ['Nei. Når noen ved søknad eller på annen måte ber om bistand, skal kommunen ta stilling til om personen er vanskeligstilt på boligmarkedet ([§ 7 første ledd](%s)). Loven stiller ikke krav om skriftlig søknad. Også muntlige henvendelser og henvendelser formidlet gjennom andre tjenester skal vurderes.' % P(7),
  'Ber noen tydelig om hjelp, skal henvendelsen tas imot og vurderes, også når de ikke har prøvd selv i tre uker. Egeninnsatsen er en del av vurderingen, ikke en sperre mot å søke.'],
 'Boligsosialloven § 7 første ledd; veiledningskort boligbistand', P(7)),
('anmodning', 'Hva skjer med en henvendelse på e-post eller telefon?', 'e-post telefon journalføre kobo',
 ['Gir henvendelsen uttrykk for at personen ber om hjelp til å skaffe eller beholde bolig, skal den journalføres og vurderes. Registrer den som boligbistandssak i KOBO.',
  'Gjelder det bare spørsmål om hvor man finner bolig, gis generell veiledning først, med [boligloggen](%s).' % INT['boliglogg']],
 'Veiledningskort boligbistand; BOL 2.1.4', R214),

('vurdering', 'Hva skal vurderes?', 'vurdering vanskeligstilt egnet bolig målgruppe ønsker samarbeid',
 ['Etter loven:\n- Er personen vanskeligstilt på boligmarkedet (§ 4)?\n- Gjelder det å skaffe eller å beholde en egnet bolig?\n- Hvilken bistand er nødvendig, og hvilken art og omfang passer behovet (§ 6)?\n- Hva ønsker personen selv? Kommunen skal så langt som mulig samarbeide med den som skal motta bistanden, og ta hensyn til ønskene ([§ 7 tredje ledd](%s)).' % P(7),
  'Etter vår praksis: hva har personen prøvd selv (boliglogg, avslag, visninger)? Dette står i veiledningskortet, ikke i loven.',
  'Skillet mot sosialtjenesteloven (Nav) og helse- og omsorgstjenesteloven må vurderes i hver sak.'],
 'Boligsosialloven §§ 4, 6 og 7; veiledningskort boligbistand; Statsforvalteren', P(7)),
('vurdering', 'Innhenting av opplysninger og samtykke', 'samtykke opplysninger dokumentasjon folkeregisteret skatt § 9',
 ['Opplysninger skal så langt som mulig hentes inn i samarbeid med personen, eller slik at personen vet om det ([§ 9 første ledd](%s)).' % P(9),
  'Når det er nødvendig for oppgavene etter loven:\n- kan kommunen kreve opplysninger fra andre offentlige organer, og fra organisasjoner og private som utfører oppgaver for det offentlige. Om opplysninger underlagt taushetsplikt kan gis, avgjøres etter reglene som gjelder for organet som gir dem.\n- kan kommunen hente opplysninger fra Folkeregisteret og skattemyndighetene uten hinder av taushetsplikt.',
  'Samtykket i søknadsskjemaet er frivillig. Uten samtykke behandles søknaden likevel, men søker må kanskje skaffe mer dokumentasjon selv. Muntlige opplysninger som har betydning for saken, skal noteres (forvaltningsloven § 11 d).'],
 'Boligsosialloven § 9; veiledningskort boligbistand; forvaltningsloven § 11 d', P(9)),

('vedtak', 'Når skal det fattes enkeltvedtak?', 'enkeltvedtak innvilge avslå',
 ['En avgjørelse om å gi eller avslå bistand er et enkeltvedtak ([§ 7 første ledd](%s)). Både innvilgelse og avslag skal altså gis som vedtak.' % P(7)],
 'Boligsosialloven § 7', P(7)),
('vedtak', 'Hva skal vedtaket inneholde?', 'begrunnelse innhold vedtak mal hovedinnholdet',
 ['Boligsosialloven krever at hovedinnholdet i bistanden angis i vedtaket når bistand innvilges ([§ 7 annet ledd](%s)). Resten følger av forvaltningsloven:\n- hvilke regler vedtaket bygger på\n- de faktiske forholdene som er lagt til grunn\n- hvilke hensyn som har vært avgjørende\n- informasjon om klagerett, klagefrist, klageinstans og fremgangsmåte, og om retten til å se sakens dokumenter' % P(7),
  'Vedtaksmal i Lørenskog: [ikke avklart]'],
 'Boligsosialloven § 7 annet ledd; forvaltningsloven §§ 24, 25 og 27', P(7)),
('vedtak', 'Hvem fatter vedtaket, og hvem følger opp?', 'vedtaksmyndighet nav boveileder markedskontakt',
 ['Søknaden behandles i KOBO. Ved vedtak om boligbistand bistår boveiledere i Nav, og markedskontakten på Boligkontoret bistår brukere med vedtak. Booppfølgere i Nav følger opp dem som bor på midlertidig botilbud.',
  'Hvem som fatter vedtaket: [ikke avklart]'],
 'Veiledningskort boligbistand', INT['veiledningskort']),

('klage', 'Hvem er klageinstans?', 'klage statsforvalteren klagefrist',
 ['Statsforvalteren er klageinstans ([§ 7 fjerde ledd](%s)). Ellers gjelder forvaltningslovens regler: klagefristen er tre uker fra vedtaket er mottatt. Kommunen vurderer klagen først og kan endre vedtaket selv. Blir det stående, sendes klagen til Statsforvalteren.' % P(7)],
 'Boligsosialloven § 7 fjerde ledd; forvaltningsloven §§ 29 og 33', P(7)),

('praksis', 'Slik er saksgangen hos oss', 'saksgang veiledningskort søknad nav kobo',
 ['- Generell veiledning først\n- Egeninnsats i minst tre uker (unntak: under én måned til de står uten bolig, eller de ber tydelig om hjelp)\n- Søknad med dokumentasjon, sendt til Nav Lørenskog\n- Vurdering og vedtak, behandlet i KOBO',
  'Se [veiledningskortet](%s) og BOL 2.1.4.' % INT['veiledningskort']],
 'Veiledningskort boligbistand; BOL 2.1.4', R214),
('praksis', 'Hva vi ikke gjør', 'henvisning gosys teams',
 ['Det gamle henvisningsskjemaet er gått ut. Vi sender ikke interne henvisninger, Gosys-oppgaver eller Teams-meldinger. Brukeren søker selv, eventuelt sammen med veileder i Nav.'],
 'Veiledningskort boligbistand', INT['veiledningskort']),
]
Q = [(g, sp, so, [_c.lenk(a) for a in sv], _c.lenk(k), u) for (g, sp, so, sv, k, u) in Q]
