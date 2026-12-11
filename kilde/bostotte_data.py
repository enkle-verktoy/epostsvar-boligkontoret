# Oppslag bostøtte for saksbehandlere. Kilde: Husbankens veileder i regelverk for bostøtte (sist oppdatert 29.06.2026) og BOL 2.5.5.
# Format: [lenketekst](url), linjer som starter med "- " blir punktliste, [Gult felt] = ikke avklart.

V = 'https://www.husbanken.no/kommune/bostotte/veileder-i-regelverk-for-bostotte/'
S = V + 'saksbehandle-ny-soknad/'
SO = S + 'opplysninger-om-soker-og-andre-som-bor-i-boligen/'
SB = S + 'opplysninger-om-boligen-og-boutgiftene/'
SI = S + 'opplysninger-om-inntekt-og-formue/'
A = V + 'andre-oppgaver-i-bostottearbeidet/'
import bostotte_grenser as _g
VEILEDER_DATO = '29.06.2026'

GRUPPER = [
 ('hvem', 'Hvem kan få bostøtte'),
 ('husstand', 'Husstand og Folkeregisteret'),
 ('bolig', 'Boligen'),
 ('utgift', 'Boutgifter'),
 ('inntekt', 'Inntekt og formue'),
 ('soknad', 'Søknad, frister og endringer'),
 ('klage', 'Klage, kontroll og tilbakebetaling'),
 ('annet', 'Fullmakt, utbetaling og samarbeid'),
]

# (gruppe, spørsmål, søkeord, svar-avsnitt, kilde-tekst, kilde-url)
Q = [
# ---------- HVEM ----------
('hvem', 'Hvem kan få bostøtte?', 'vilkår rett alder 18 under 18 lovlig bosatt',
 ['- Over 18 år, eller under 18 år med egne barn som bor i boligen.\n- Søker må bo i boligen selv, og det må være søkers faste bolig.\n- Søker er den som er ansvarlig for boutgiftene.\n- Søker må være registrert i Folkeregisteret og lovlig bosatt i Norge.',
  'Personer som bare har D-nummer eller DUF-nummer, har ikke rett til bostøtte fordi de ikke er registrert som bosatt i Folkeregisteret. Det betyr ikke at de oppholder seg ulovlig i Norge. Får de fødselsnummer, kan de søke bostøtte fra da.'],
 'Veilederen 2.3.1; bustøttelova §§ 2 og 3', SO + 'hvem-har-rett-til-bostotte/'),

('hvem', 'Kan studenter få bostøtte?', 'student elev lærling lånekassen studere',
 ['Hovedregel: nei. Studenter, elever og lærlinger over 18 år med rett til lån eller stipend fra Lånekassen har ikke rett til bostøtte, også om de lar være å søke Lånekassen. Det gjelder også flyktninger med flyktningstipend. Den som skal fortsette å studere til høsten, regnes som student også om sommeren.',
  'Unntak, de kan få bostøtte når:',
  '- de bor sammen med barn under 18 år\n- søker er forelder og bor med eget barn over 18 år som studerer\n- de mottar AAP, uføretrygd, kvalifiseringsstønad, introduksjonsstønad, tiltakspenger eller supplerende stønad til ufør flyktning\n- utdanningen er et arbeidsrettet tiltak etter avtale med Nav eller kommunen (krever dokumentasjon, for eksempel vedtak eller oppfølgingsplan)\n- eleven tar grunnskoleopplæring\n- studenten har ettervern fra barnevernet (til 25 år)\n- eleven eller lærlingen begynte i videregående i året de fylte 25 år eller senere (bekreftelse fra skolen holder)\n- de har fått avslag fra Lånekassen',
  'Lærlinger med godkjent lærekontrakt har rett til ytelser fra Lånekassen og får ikke bostøtte. Lærlinger uten lærekontrakt kan søke.'],
 'Veilederen 2.3.2; bustøttelova § 4', SO + 'studenter,-elever,-laerlinger,-personer-i-forst/'),

('hvem', 'Søker bor sammen med en student. Hva da?', 'student i husstanden bor sammen med student barn studerer borte',
 ['Den som bor sammen med en person som ikke har rett til bostøtte (student eller i førstegangstjeneste), har heller ikke rett. Unntak: foreldre som bor sammen med egne barn som er studenter, kan få bostøtte.',
  'Bor studenten på studiestedet:',
  '- E-søknad: studenten må melde flytting hvis hun eller han ikke bor sammen med søker.\n- Papirsøknad eller løpende sak: du kan fjerne studenten fra saken når det er dokumentert at studenten bor borte, for eksempel med leiekontrakt på studiestedet.'],
 'Veilederen 2.3.2 og 2.3.5; bustøttelova § 4', SO + 'studenter,-elever,-laerlinger,-personer-i-forst/'),

('hvem', 'Førstegangstjeneste', 'førstegangstjeneste militær verneplikt siviltjeneste',
 ['Den som avtjener førstegangstjeneste, har ikke rett til bostøtte. Bor en sønn eller datter hjemme under tjenesten, skal hun eller han være med på søknaden, og søker får avslag.',
  'Bor personen borte under tjenesten, skal hun eller han fjernes fra søknaden. På papirsøknad kan du kreve dokumentasjon hvis du er i tvil.'],
 'Veilederen 2.3.2 og 2.3.5', SO + 'studenter,-elever,-laerlinger,-personer-i-forst/'),

('hvem', 'Søker eller noen i husstanden er på institusjon eller i fengsel', 'institusjon sykehjem fengsel soning sykehus',
 ['Beboere i institusjon der det tas vederlag etter inntekt (sykehus, sykehjem og lignende), har ikke rett til bostøtte.',
  'Har personen fortsatt tilknytning til hjemmet og boligen ikke er leid ut, kan bostøtten beholdes. Tommelfingerregel: opphold inntil 6 måneder godkjennes. Lengre fravær vurderes individuelt, og du bør konferere med Husbanken. Søker må være folkeregistrert på adressen og ha boutgifter der.',
  'Delvis opphold på sykehjem: bostøtten kan beholdes til oppholdet blir permanent. Da skal flytting meldes. Kommer en ektefelle eller samboer på institusjon, kan personen fjernes fra saken, og den som bor i boligen, kan søke.'],
 'Veilederen 2.3.2', SO + 'studenter,-elever,-laerlinger,-personer-i-forst/'),

('hvem', 'Flyktninger, D-nummer og nyankomne barn', 'flyktning d-nummer duf fødselsnummer introduksjonsprogram nyankommen',
 ['- Minst én voksen må ha fødselsnummer og være lovlig bosatt for at søknaden kan behandles. Har ingen av de voksne fødselsnummer, kan søknaden ikke behandles før de får det. Den gjelder fra tidspunktet fødselsnummer er tildelt.\n- Har én voksen fødselsnummer, registrerer du søknaden på henne eller ham og legger til de andre etter hvert. Tidligere terminer etterbehandles ikke.\n- Får barn status «bosatt» senere enn foreldrene, kan de tas med fra tidspunktet foreldrene ble bosatt.\n- Deltakere i introduksjonsprogrammet registreres som hovedregel ikke som studenter.'],
 'Veilederen 2.3.1, 2.3.2 og 2.3.5', SO + 'hvem-har-rett-til-bostotte/'),

# ---------- HUSSTAND ----------
('husstand', 'Hvem regnes med i husstanden?', 'husstand folkeregistrert alle bor adresse 1. i måneden situasjonsdato',
 ['Både de som faktisk bor i boligen, og alle som er registrert i Folkeregisteret som bosatt på adressen, regnes med. Det er situasjonen den 1. i måneden (situasjonsdato) som gjelder.',
  'Personer som bor borte i perioder, for eksempel pendlere, sjøfolk og personer med midlertidig institusjonsopphold, er fortsatt en del av husstanden. Studenter som har flyttet til studiestedet uten å melde flytting, fjernes fra saken.',
  'Den som flytter utenfor Norden for minst seks måneder, skal melde det til Folkeregisteret. Er fraværet over seks måneder, kan du slette saken.'],
 'Veilederen 2.3.3; forskrift om bostøtte § 10; Folkeregisterhåndboken [§ 5-1 bosted](https://www.skatteetaten.no/rettskilder/type/handboker/folkeregisterhandboken/gjeldende/kapittel5-bosted/ID-5-1.001/) og [§ 6-3 utflytting](https://www.skatteetaten.no/rettskilder/type/handboker/folkeregisterhandboken/gjeldende/kapittel6-den-enkeltes-meldeplikt-til-folkeregisteret/ID-6-3.001/)', SO + 'opplysninger-om-husstand/'),

('husstand', 'Noen i husstanden er ikke folkeregistrert på adressen', 'ikke folkeregistrert flytting meldt ev05 ev48 bruksenhetsnummer',
 ['Som hovedregel må alle være registrert som bosatt på søknadsadressen den 1. i måneden. Er de ikke det:',
  '- søker: vedtak «EV05 ikke bosatt»\n- voksen biperson: avvisning «EV48 biperson ikke bosatt»\n- barn: vanlig vedtak, men barnet er ikke med i beregningen',
  'Flytter noen før eller senest på situasjonsdato, og flyttingen registreres i Folkeregisteret innen den 25. i søknadsmåneden, godkjennes det automatisk.',
  'Adressen må ha bruksenhetsnummer (bolignummer). Opplysningene må være registrert i Folkeregisteret senest dagen før vedtakskjøringen.'],
 'Veilederen 2.3.4 og 2.3.5', SO + 'registrering-i-folkeregisteret/'),

('husstand', 'Når kan Folkeregisteret overstyres?', 'overstyring overstyre folkeregisteret unntak flyttemelding',
 ['Husbanken kan i særlige tilfeller se bort fra Folkeregisteret og vurderer det i hver sak. Det krever dokumentasjon av den faktiske situasjonen. Eksempler fra veilederen:',
  '- søker er svekket av alder eller sykdom og har ikke fått meldt flytting\n- sosiale årsaker: sykdom eller død i nærmeste familie, traumatiske familieforhold, rehabilitering\n- institusjonsopphold har hindret søker i å ivareta sine interesser\n- én ektefelle flytter til omsorgsbolig: begge kan søke og få bostøtte\n- samlivsbrudd der en forelder nekter å skrive under flyttemelding for barnet, når det dokumenteres hvor barnet bor\n- husstandsmedlem i utlandet, når det dokumenteres at fraværet er varig\n- verge eller pårørende burde ha meldt flytting\n- en person nekter å melde flytting, når det er bevist at hun eller han har flyttet',
  'At søker er innvandrer, er ikke nok i seg selv. Særlig dårlig kjennskap til norske regler kan vurderes.',
  'Samlivsbrudd og barn: Har den ene forelderen nektet å skrive under på flyttemeldingen, avviser Folkeregisteret meldingen. Folkeregisteret kan likevel endre adressen ved vedtak ([Folkeregisterhåndboken § 6-5](https://www.skatteetaten.no/rettskilder/type/handboker/folkeregisterhandboken/gjeldende/kapittel6-den-enkeltes-meldeplikt-til-folkeregisteret/ID-6-5.001/)) når barnet har bodd bare på den nye adressen i mer enn seks måneder, eller mest der i en periode på tolv måneder. Før det kan Husbanken overstyre i bostøttesaken når det dokumenteres hvor barnet faktisk bor.'],
 'Veilederen 2.3.5; forskrift om bostøtte § 10; [Folkeregisterhåndboken § 6-5](https://www.skatteetaten.no/rettskilder/type/handboker/folkeregisterhandboken/gjeldende/kapittel6-den-enkeltes-meldeplikt-til-folkeregisteret/ID-6-5.001/)', SO + 'overstyring-av-folkeregisteret/'),

('husstand', 'Delt fast bosted eller samvær?', 'delt fast bosted barn samvær begge foreldre',
 ['Barn med delt fast bosted kan være med på begge foreldrenes søknad. Avtalen må være registrert i Folkeregisteret. Søker trenger ikke dokumentere den, Husbanken henter den selv. Hvor mye barnet overnatter hos hver, har ingen betydning.',
  'Ved samvær (ikke delt fast bosted) regnes barnet som bosatt der det er folkeregistrert. Bor barnet i virkeligheten mest et annet sted, må det bekreftes av tredjepart for at Husbanken skal vurdere overstyring.'],
 'Veilederen 2.3.3 og 2.3.5; forskrift om bostøtte § 10; [Folkeregisterhåndboken: delt bosted for barn](https://www.skatteetaten.no/rettskilder/type/handboker/folkeregisterhandboken/gjeldende/familie/ID-14-6.001/ID-14-6.015/)', SO + 'opplysninger-om-husstand/'),

('husstand', 'Meldeplikt til Folkeregisteret', 'meldeplikt folkeregisteret feil adresse skatteetaten tips',
 ['Blir du i arbeidet kjent med at opplysninger avviker fra Folkeregisteret, har du meldeplikt ([folkeregisterloven § 7-1](https://www.skatteetaten.no/rettskilder/type/handboker/folkeregisterhandboken/gjeldende/kapittel7-meldeplikt-for-offentlige-myndigheter-og-virksomheter/ID-7-1.001/)). Meld via «Tips om feil i Folkeregisteret» på skatteetaten.no.',
  'Som utleier plikter kommunen også å melde fra når husstander flytter inn og ut av kommunale boliger.'],
 'Veilederen 2.3.4 og 2.3.5; [Folkeregisterhåndboken § 7-1](https://www.skatteetaten.no/rettskilder/type/handboker/folkeregisterhandboken/gjeldende/kapittel7-meldeplikt-for-offentlige-myndigheter-og-virksomheter/ID-7-1.001/)', SO + 'registrering-i-folkeregisteret/'),

('husstand', 'Søker har sperret adresse', 'sperret adresse fortrolig strengt fortrolig beskyttelse',
 ['Søkere med sperret adresse kan ikke søke digitalt og må bruke papirskjema. Kryss «ja» for at adressen er lik Folkeregisteret, og «ja» for at boligen er godkjent. Fortrolig og strengt fortrolig behandles likt.'],
 'Veilederen 2.3.6', SO + 'saker-med-sperret-adresse-etter-beskyttelsesinstruksen/'),

# ---------- BOLIG ----------
('bolig', 'Hvilke krav stilles til boligen?', 'godkjent bolig krav egen inngang bad kjøkken hybel sokkel fritidsbolig',
 ['- Godkjent som bolig av plan- og bygningsmyndigheten, og alle rom godkjent som oppholdsrom.\n- Egen inngang, ikke gjennom en annens bolig.\n- Eget bad og toalett, kjøkkenfunksjon og plass til hvile.',
  'Ikke bostøtte til hospits, pensjonat, hotell, institusjon, mobilhjem, næringseiendom, hytte eller fritidsbolig. Fritidsboliger får automatisk avslag ut fra Eiendomsregisteret.',
  'Sokkelleiligheter som ikke er skilt ut som egen boenhet, kan godkjennes når alle hovedfunksjoner er inne i boenheten og rommene er godkjent for varig opphold. Plan og bygg har dokumentasjonen. Har de den ikke, legges utleiers eller søkers beskrivelse til grunn.'],
 'Veilederen 2.4.1; bustøttelova § 5', SB + 'krav-til-boligen/'),

('bolig', 'Bokollektiv: når kan det gis bostøtte?', 'bokollektiv kollektiv bofellesskap dele bolig sosialfaglig helse hb 9.s.08',
 ['Det kan gis bostøtte til personer som av helse- eller sosialfaglige årsaker bor i bofellesskap uten å høre til samme husstand. Terskelen for sosialfaglig begrunnelse er lav, og det er du som saksbehandler som gjør den faglige vurderingen. Husbanken legger kommunens skjønn til grunn.',
  'Eksempler som kan gi grunnlag: overgangsfaser (samlivsbrudd, institusjon, soning, rehabilitering), nyankomne som trenger sosial støtte, psykiske helseutfordringer eller sosial isolasjon, fysiske begrensninger eller kronisk sykdom.',
  'Gir ikke grunnlag: å bo sammen for å dele utgifter, ønske om selskap uten dokumentert behov, og personer som utgjør én naturlig husstand (kjærester, ektefeller, foreldre og voksne barn, søsken). Det gjelder også med separate leiekontrakter. Venner som kjøper bolig sammen, er én husstand.',
  'Dokumentasjon:',
  '- papirsøknad og skjema HB 9.S.08 Opplysninger om bokollektiv\n- fullstendig leiekontrakt som viser søkers andel av husleien\n- har søker kontaktperson i kommunen: du kontakter vedkommende og får bekreftet behovet\n- har søker ikke kontaktperson: attest fra behandler som bekrefter helse- eller sosialfaglige grunner',
  'Krav til boligen: godkjent helårsbolig, rommet godkjent som oppholdsrom, tilgang til kjøkken og bad, egnet for flere. Vær særlig oppmerksom når det er barn.',
  'Bor eier eller utleier selv i boligen og leier ut rom, er det hybel, ikke kollektiv. Unntak kan gjøres når leietaker av helse- eller sosialfaglige grunner trenger botilbudet hos akkurat denne utleieren.'],
 'Veilederen 2.4.1 «Om bokollektiv»; bustøttelova § 5 andre ledd; BOL 2.5.5', SB + 'krav-til-boligen/'),

('bolig', 'Spesialtilpasset bolig og høyere boutgiftstak', 'spesialtilpasset funksjonsnedsettelse rullestol tilpasset bolig forhøyet tak',
 ['Boutgiftstaket økes med 5 724 kr per år når to vilkår er oppfylt: noen i husstanden har nedsatt funksjonsevne og behov for tilpasningen, og boligen er spesialtilpasset slik at boutgiftene blir høyere. Kryss av for spesialtilpasset bolig i systemet. Søker må beskrive tilpasningene og dokumentere finansieringen.',
  'Gir ikke forhøyet tak: behov for rullator eller enkle hjelpemidler, omsorgsbolig finansiert med tilskudd, funksjonsfrisk person i tilpasset bolig, eller tilpasning som er fullfinansiert av Nav eller kommunen.'],
 'Veilederen 2.4.3; forskrift om bostøtte § 3', SB + 'ovre-grense-for-boutgifter/'),

# ---------- BOUTGIFTER ----------
('utgift', 'Hva godkjennes som boutgifter?', 'boutgifter husleie felleskostnader lån renter avdrag eiendomsskatt',
 ['- Leid bolig: husleien per situasjonsdato.\n- Borettslag, sameie, aksje- eller obligasjonsleilighet: felleskostnader og renter, avdrag og gebyr på boliglån.\n- Annen eid bolig: renter, avdrag og gebyr, driftsutgifter med fast beløp (15 262 kr per år), kommunale avgifter etter kommunens gjennomsnitt, eiendomsskatt og festeavgift.',
  'Alle som ikke betaler oppvarming gjennom husleie eller felleskostnader, får et fast tillegg på 7 631 kr per år. Det legges til automatisk. Er strøm inkludert i husleien, er den en del av husleien. Ellers godkjennes leiekontrakten som den er, også om den dekker kabel-TV, garasje og lignende.'],
 'Veilederen 2.4.2; forskrift om bostøtte § 2', SB + 'boutgifter/'),

('utgift', 'Hvilken dokumentasjon trengs for boutgiftene?', 'dokumentasjon leiekontrakt kommunal bolig framleie muntlig familie kontoutskrift',
 ['- Kommunal bolig: søker trenger ikke dokumentere husleien, kommunen har oversikten.\n- Privat leie: underskrevet leiekontrakt. Ved uklarhet, kontakt søker eller utleier.\n- Framleie eller muntlig avtale: kvittering, husleiebok eller bekreftelse fra utleier, etter en vurdering av hva som er troverdig.\n- Leie fra familiemedlem: leiekontrakt og kontoutskrift som viser betalt husleie. Er leieforholdet ikke nytt, kontoutskrift for de siste 3 månedene.\n- Borettslag og sameie: kopi av innbetalt husleie eller felleskostnader.\n- Boliglån: nedbetalingsplan, eller låneavtale og innbetalte renter og avdrag.'],
 'Veilederen 2.4.2 og 2.7', SB + 'boutgifter/'),

('utgift', 'Boliglån: hva godkjennes?', 'boliglån refinansiering gjeldsordning rammelån forbrukslån startlån',
 ['Bare lån til boligformål. Ikke billån med pant i boligen, forbrukslån eller lignende. Lånet kan som hovedregel ikke være større enn kjøpesum, byggesum eller innskudd. Høyere lån kan godkjennes ved nødvendige utbedringer (ikke generell oppussing), reetablering etter samlivsbrudd og refinansiering ved betalingsproblemer.',
  '- Gjeldsordning: vilkårene i avtalen legges til grunn.\n- Refinansiering: bare den delen som tilsvarer saldoen på det opprinnelige boliglånet. Er lånet refinansiert med startlån eller for å hindre tvangssalg, kan hele lånet legges til grunn.\n- Etablerings- og tinglysingsgebyr tas ikke med.'],
 'Veilederen 2.4.2', SB + 'boutgifter/'),

('utgift', 'Søker betaler ikke husleien. Kan bostøtten stanses?', 'restanse misligholder betaler ikke husleie stanse',
 ['Nei. Søker har fortsatt juridisk ansvar for boutgiftene, og mislighold gir ikke grunnlag for å stanse bostøtten. Bostøtten kan bare utbetales til kommunen med søkers skriftlige samtykke (transport), og ikke for gammel restanse.'],
 'Veilederen 2.3.1, 2.4.2 og 3.9', SB + 'boutgifter/'),

('utgift', 'Boutgiftstaket i Lørenskog', 'boutgiftstak øvre grense lørenskog tak maks grenseverdier husleie høy husleie',
 ['Lørenskog har %s kr høyere tak enn landet ellers. Taket gjelder fra %s:' % (_g.kr(_g.LORENSKOG_TILLEGG), _g.GJELDER_FRA),
  _g.liste(),
  'Boutgifter over taket tas ikke med i beregningen. Spesialtilpasset bolig gir %s kr mer per år. Taket er ikke det samme som Navs veiledende husleietak, som gjelder økonomisk stønad.' % _g.kr(_g.SPESIAL_TILLEGG),
  'Satsene endres vanligvis 1. juni. Gjeldende tall står i [Grenseverdier i bostøttesystemet](%s) (krever innlogging) og i [forskrift om bostøtte § 3](%s). Tallene her er kontrollert mot bostøttesystemet, %s.' % (_g.SYSTEM, _g.LOV, _g.KONTROLLERT)],
 'Bostøttesystemet, Grenseverdier; forskrift om bostøtte § 3; veilederen 2.4.3; BOL 2.5.5.', SB + 'ovre-grense-for-boutgifter/'),

# ---------- INNTEKT ----------
('inntekt', 'Hvilken inntekt teller?', 'inntekt a-ordningen brutto lønn trygd kontantprinsipp under 20 år barn',
 ['- Månedlig inntekt hentes fra a-ordningen, brutto. Det er utbetalingstidspunktet som teller, også for feriepenger og etterbetalinger.\n- Inntekten til barn under 18 år teller ikke. Inntekten til voksne under 20 år teller ikke når de ikke er hovedsøker.\n- Søker kan ikke endre inntekt fra a-ordningen. Endres inntekten i a-ordningen etter vedtak, beregnes saken på nytt automatisk.\n- Meldepliktige inntekter (kapitalinntekt, næringsinntekt, inntekt fra utlandet) og netto formue oppgir søker som forventet årsbeløp. Ellers brukes siste skatteoppgjør.\n- Skattefrie leieinntekter, for eksempel fra utleie av rom, regnes som inntekt. Sjekk da at det faktisk er to husstander, og at leietaker ikke er i nær relasjon til søker.\n- Hver person kan ha 6 886 kr i kapitalinntekt per år uten at det teller.'],
 'Veilederen 2.5 og 2.5.1; forskrift om bostøtte § 5', SI + 'inntekt/'),

('inntekt', 'Søker mener inntekten er feil', 'feil inntekt klage inntekt arbeidsgiver a-ordningen skatteetaten for høy inntekt inntektsberegning hb 9.s.12',
 ['Inntekten hentes automatisk fra a-ordningen hos Skatteetaten. Kommunen og Husbanken kan ikke endre den. Det er utbetalingsmåneden som teller, ikke når inntekten ble opptjent.',
  'Mener søker at inntekten er feil, må hun eller han først kontakte den som har utbetalt inntekten (arbeidsgiver eller Nav) og få den rettet. Blir inntekten rettet i a-ordningen, beregnes bostøtten på nytt automatisk, og søker trenger ikke å klage.',
  'Søker kan selv se hva som er meldt inn: logg inn på [skatteetaten.no](https://www.skatteetaten.no/), velg «Meg selv», gå til «Våre opplysninger om deg» og «Inntekter og arbeidsforhold». Under hver arbeidsgiver viser «Se mer om inntekt» hva som er meldt inn per måned.',
  'Er inntekten fortsatt feil etter at søker har tatt kontakt, kan søker klage. Husbanken har eget skjema: [HB 9.S.12 Bostøtte – klage på månedlige inntekter](https://nedlasting.husbanken.no/Filer/9s12.pdf).'],
 'Veilederen 2.5.1 og 3.8; HB 9.S.12', SI + 'inntekt/'),

('inntekt', 'AAP og dagpenger: tre utbetalinger i én måned', 'aap dagpenger meldekort tre utbetalinger to tredeler',
 ['AAP og dagpenger utbetales hver 14. dag. I måneder med tre utbetalinger regnes bare to tredeler av ytelsen med.'],
 'Veilederen 2.5.1; forskrift om bostøtte § 5', SI + 'inntekt/'),

('inntekt', 'Hva er inntektsgrensen?', 'inntektsgrense for høy inntekt grense hvor mye kan tjene',
 ['Inntektsgrensen avhenger av antall i husstanden, antall barn under 18, kommunen (Lørenskog har høyere boutgiftstak), om boligen er spesialtilpasset og om det er en ung ufør i husstanden. Overstiger inntekten grensen, gis det ikke bostøtte uansett hvor høye boutgiftene er.',
  'Slik beregnes bostøtten: godkjente boutgifter (opp til taket) minus egenandel, ganget med 73,7 prosent. Egenandelen bygger på vektet inntekt: inntekten deles på 1 for første person, pluss 0,13 for hver annen voksen og 0,15 for hvert barn. Eksempel: tre voksne med 300 000 kr gir 300 000 / 1,26 = 238 095 kr.',
  'Minste egenandel er 26 576 kr per år. Minste utbetaling er 63 kr i måneden.',
  'Øvre inntektsgrense per måned i Lørenskog (%s), uten ung ufør, enslig alderspensjonist eller spesialtilpasset bolig:' % _g.KONTROLLERT,
  _g.inntekt_liste(),
  'Større husstander og de særlige gruppene: se [Grenseverdier i bostøttesystemet](%s).' % _g.SYSTEM,
  'Bruk [bostøttekalkulatoren](https://tjenester.husbanken.no/bostotte-kalkulator/index.html) eller «Finn inntektsgrensen til husstanden din» på [husbanken.no](https://www.husbanken.no/person/bostotte/kan-jeg-faa-bostotte/) for å finne grensen i en konkret sak.'],
 'Bostøttesystemet, Grenseverdier; veilederen 2.4.4, 2.5.1 og 2.9; forskrift om bostøtte §§ 1, 4, 7 og 13; BOL 2.5.5', S + 'beregning-og-utbetaling/'),

('inntekt', 'Unge uføre og enslige alderspensjonister', 'ung ufør alderspensjon enslig gunstigere',
 ['Unge uføre (uføretrygdet med virkning før fylte 26 år, eller født med funksjonsnedsettelse) får en gunstigere egenandel og får automatisk kode 04 i systemet. Det gjelder ikke tidsbegrenset uførestønad eller AAP.',
  'Enslige med alderspensjon har også høyere inntektsgrenser i beregningen av egenandelen.'],
 'Veilederen 2.4.4; forskrift om bostøtte § 4', SB + 'egenandel-av-boutgiftene/'),

('inntekt', 'Formue', 'formue sparepenger fribeløp bankinnskudd barns formue',
 ['65 prosent av netto formue over fribeløpet legges til inntekten.',
  '- Leid bolig: fribeløp 344 231 kr, uansett antall i husstanden.\n- Eid bolig: fradrag for formuesverdien av boligen, inntil 722 883 kr.\n- Barns formue teller ikke. Er den lignet på foreldrene, må den oppgis på eget skjema.\n- Engangserstatning ved personskade til unge under 21 år registreres ikke.'],
 'Veilederen 2.5.2; forskrift om bostøtte § 6', SI + 'formue/'),

('inntekt', 'Inntekt eller formue i utlandet', 'utlandet utenlandsk inntekt formue flyktning krig',
 ['All inntekt og formue i eller fra utlandet regnes med brutto i norske kroner. Søker oppgir forventet beløp per 31.12. Dokumenteres det at inntekten eller formuen ikke er tilgjengelig for søker og ikke vil bli det, kan den holdes utenfor. Det gjelder særlig søkere fra krigsutsatte områder.'],
 'Veilederen 2.5.1 og 2.5.2', SI + 'inntekt/'),

# ---------- SØKNAD ----------
('soknad', 'Søknadsfrist og utbetaling', 'frist 25 utbetaling 20 helg helligdag termin',
 ['- Søknadsfrist: den 25. hver måned. Kommer søknaden på papir og den 25. er helg eller helligdag, er fristen neste virkedag.\n- Utbetaling: den 20. måneden etter. Er den 20. helg eller helligdag, utbetales bostøtten virkedagen før.\n- Se Husbankens [tidsplan og utbetalingsdatoer](https://www.husbanken.no/person/bostotte/utbetalingsdatoer/).'],
 'Veilederen 2.2; BOL 2.5.5', S + 'soknadsfrist-og---form/'),

('soknad', 'Papirsøknad: hvilken termin?', 'papirsøknad termin registrere hb 9.s.01 flyttet etter situasjonsdato',
 ['Papirsøknad (HB 9.S.01) registreres av saksbehandler. Søknader som kom inn før fristen, registreres på terminen fristen gjelder.',
  'Gjelder søknaden en adresse søker har flyttet til etter situasjonsdato, og flyttingen er registrert i Folkeregisteret, kan du registrere den på neste termin etter avtale med søker. Er adressen ikke registrert i Folkeregisteret, må den registreres på terminen fristen gjelder. Du kan ikke vente til Folkeregisteret er oppdatert.',
  'Mangler kontonummer, kontakter du søker.'],
 'Veilederen 2.2; BOL 2.5.5', S + 'soknadsfrist-og---form/'),

('soknad', 'Søknaden mangler opplysninger', 'mangler mangelbrev in09 avvisning rettet sak v09 ufullstendig',
 ['- Marker feilen i systemet. Søker får automatisk mangelbrev (IN09). Unntak: biperson registrert på to saker.\n- Er feilen fortsatt markert når systemet stenger, får saken avvisningsvedtak.\n- Rettes søknaden innen én måned etter fristen, regnes den likevel som kommet i tide. Journalfør som klage og velg rettet sak. Søker trenger ikke klage, og det holder at du bekrefter opplysningene.\n- Skal du legge inn nye eller endrede opplysninger som søker ikke kjenner til, må søker varsles først.\n- Husbanken retter ikke saker på grunnlag av telefonhenvendelser.'],
 'Veilederen 2.2.1 og 3.3; forskrift om bostøtte § 9', S + 'soknadsfrist-og---form/naar-soknaden-er-ufullstendig/'),

('soknad', 'Avslag for høy inntekt: må søker søke på nytt?', 'avslag for høy inntekt videreført tre avslag søke på nytt v03',
 ['Nei, ikke med en gang. Søknaden behandles automatisk på nytt de to neste månedene. Etter tre avslag stoppes den, og søker må søke på nytt. Avslaget videreføres ikke hvis søker er utvandret, død, har flyttet, allerede har en ny søknad, eller står på en annen sak.'],
 'Veilederen 2.2.1; forskrift om bostøtte § 9', S + 'soknadsfrist-og---form/naar-soknaden-er-ufullstendig/'),

('soknad', 'Søker har flyttet', 'flytte flyttet ny adresse ny søknad stopper',
 ['Den som flytter, må sende ny søknad. En flyttemelding til Folkeregisteret stopper saken automatisk. Søker kan også stoppe bostøtten selv i Min bostøtte. Kan søker ikke logge inn, må hun eller han henvende seg skriftlig til kommunen.',
  'Ny søknad kan ikke sendes før den nye adressen er registrert i Folkeregisteret, fordi e-søknaden henter den registrerte adressen. Råd søker til å melde flytting på [skatteetaten.no](https://www.skatteetaten.no/flytte/) så snart innflyttingsdatoen er kjent, og oppgi den datoen. Flytting kan meldes tidligst 31 dager før. Registreringen tar ofte et par uker.'],
 'Veilederen 3.4; husbanken.no; BOL 2.5.5', A + 'korrigere-eksisterende-saker/'),

('soknad', 'Hva må søker melde fra om?', 'endring melde fra kontonummer inntekt husstand student min bostøtte korrigere',
 ['Søker må melde fra om:',
  '- noen flytter inn eller ut\n- endringer i nærings-, kapital- eller utenlandsinntekt og netto formue\n- endringer i boutgifter\n- noen blir student eller begynner eller slutter i førstegangstjeneste\n- nytt kontonummer',
  'Søker kan korrigere i Min bostøtte. Kommunen kan også korrigere fortløpende når vi får vite om endringer. Endringer i lønn og trygd i a-ordningen fanges opp automatisk.'],
 'Veilederen 3.4; forskrift om bostøtte § 11; husbanken.no', A + 'korrigere-eksisterende-saker/'),

('soknad', 'Kan kommunen slette en søknad?', 'slette søknad trekke søknad',
 ['Hovedregelen er at en registrert søknad ikke skal slettes. Møter søker opp personlig og ber om det, kan den slettes. Er det andre grunner, må søker varsles skriftlig først. Skriv alltid i notatfeltet hvorfor, på forrige termin.'],
 'Veilederen 3.4', A + 'korrigere-eksisterende-saker/'),

('soknad', 'En søknad er glemt eller ikke registrert', 'etterbehandling glemt søknad ikke registrert uteglemt',
 ['Er søknadsfristen overholdt, men søknaden ble glemt eller ikke registrert av kommunen, registrerer du den på neste termin og melder fra til Husbanken om hvilke terminer som skal etterbehandles.'],
 'Veilederen 3.5', A + 'etterbehandling/'),

# ---------- KLAGE OG KONTROLL ----------
('klage', 'Klage på vedtak', 'klage frist tre uker for sent ett år husbanken bodø digitalt',
 ['- Frist: tre uker fra søker mottok vedtaket. Klagen må være skriftlig og undertegnet, si hvilken termin den gjelder, og ha navn, fødselsnummer eller person-ID, adresse og kommune.\n- Søkere med eID klager digitalt i Min bostøtte. Klagen kommer da til kommunen i bostøttesystemet.\n- Søkere som har søkt på papir, sender klagen til Boligkontoret. Vi journalfører den i bostøttesystemet og oppretter den digitalt. Journalfør bare når klagen er kommet skriftlig. Gir du utsatt frist, noter det på terminen.\n- Vi vurderer klagen først: er den dokumentert, og er det en reell klage på vedtaket? Gjelder den noe søker selv kan få rettet, for eksempel feil inntekt meldt fra arbeidsgiver eller Nav, veileder vi søker om det (se «Søker mener inntekten er feil»). Skyldes vedtaket manglende opplysninger eller at biperson ikke var registrert på adressen, kan saken rettes (rettet sak). Ellers opplyser vi saken, bekrefter eller avkrefter det klager skriver, og sender klagen videre til Husbanken i bostøttesystemet.\n- Klager og vedlegg sendes aldri på e-post.',
  'For sene klager skal ikke avvises. De sendes Husbanken med årsaken til forsinkelsen. Klager som kommer mer enn ett år etter vedtaket, behandles ikke som klagesak, men forberedes og sendes likevel.',
  'Husbanken er klageinstans. Kommunen gir ikke medhold selv. Etter andre klagebehandling kan søker få saken prøvd i en uavhengig klagenemnd.'],
 'Veilederen 3.3; forvaltningsloven §§ 29 og 31; BOL 2.5.5', A + 'klage-pa-vedtak-om-bostotte/'),

('klage', 'Henlegge, slette eller trekke en klage', 'henlegge slette trekke klage',
 ['- Henlegg: når søker vil trekke klagen, eller saksgrunnlaget mangler (send først varselbrev fra «Brev» i hurtigmenyen).\n- Slett: bare når klagen er registrert på feil person eller termin, og bare papirklager.\n- Trekk: søker kan selv trekke klagen i Min bostøtte før den er overført til Husbanken.'],
 'Veilederen 3.3', A + 'klage-pa-vedtak-om-bostotte/'),

('klage', 'Rettet sak, og når kommunen eller Husbanken har registrert feil', 'feil registrert offentlig feil rettet sak v48 v09 hb 9.s.06 skjema',
 ['Har kommunen eller Husbanken registrert noe feil, eller latt være å registrere noe som sto i søknaden, kan Husbanken rette det, også etter klagefristen. Journalfør som klage og velg rettet sak.', 'Rettet sak gjelder saker med V09 (manglende opplysninger eller dokumentasjon) eller V48 (biperson ikke registrert på adressen). Bruk [skjemaet for rettet sak, HB 9.S.06, utfylt for Lørenskog](https://lorenskogkommune.sharepoint.com/sites/KIS-Eiendomsforvaltning/Delte%20dokumenter/Boligkontoret_/Skjemaer%20og%20s%C3%B8knader/Bost%C3%B8tte/Rettet%20sak%20HB%209.S.06%20L%C3%B8renskog.pdf?web=1). Oppgi alle felt som var feilmarkert eller feil registrert, og hva søker har levert, for eksempel husleie, antall rom og om oppvarming er inkludert. Send skjemaet til post@husbanken.no, merket «Bostøtte – rettet sak». Vedlegg som viser søkers navn, skal ikke sendes på e-post.'],
 'Veilederen 3.3', A + 'klage-pa-vedtak-om-bostotte/'),

('klage', 'Hva kan kommunen kontrollere, og når må søker varsles?', 'kontroll mistanke utleier posten facebook varsel paragraf 8',
 ['Etter bustøttelova § 8 kan du kontrollere opplysninger hos offentlige myndigheter, långiver, utleier, borettslag, sameie og Posten. Du kan gjøre stikkprøver. Posten bare når det er grunn til å tro at andre bor i boligen. Åpne kilder (aviser, sosiale medier) kan gi grunnlag for undersøkelser.',
  'Kontroller som er omtalt i søknaden, trenger ikke varsles. Andre kontroller må du varsle søker om så snart opplysningene er hentet: hvor du hentet dem, hvilke opplysninger og at det gjelder bostøttesaken.',
  'Husbanken ønsker foreløpig ikke at kommunen henter opplysninger fra andre, som strømleverandør, bredbåndsleverandør eller naboer. Ved konkret mistanke kontakter du Husbanken.',
  'Opplysninger du har fått i en annen rolle enn som bostøttesaksbehandler, må vurderes opp mot taushetsplikten.'],
 'Veilederen 3.6; bustøttelova § 8; BOL 2.5.5', A + 'kontroll-og-forebygging-av-feilutbetalinger/'),

('klage', 'Brev i retur', 'brev i retur returpost adresse',
 ['Kommunen står som avsender på vedtaksbrevene. Kommer brev i retur, finn ut hvorfor, for eksempel om søker fortsatt bor på adressen.'],
 'Veilederen 3.6; BOL 2.5.5', A + 'kontroll-og-forebygging-av-feilutbetalinger/'),

('klage', 'Ny beregning, etterkontroll og tilbakebetaling', 'ny beregning etterkontroll tilbakebetaling tilbakekrav for mye motregning skatteetaten trekk',
 ['- Endres inntekten i a-ordningen, beregnes bostøtten på nytt automatisk med nytt vedtak. For mye motregnes neste måned, for lite utbetales neste måned.\n- Meldepliktige inntekter etterkontrolleres hvert år når skatteoppgjøret foreligger.\n- Kan for mye utbetalt ikke motregnes, går kravet til Innkrevingsmyndigheten i Skatteetaten én gang i året.\n- Søker kan klage på vedtak om ny beregning og tilbakebetaling. Klager på tilbakebetaling sendes Husbanken så raskt som mulig.\n- Vil søker ha utsatt eller redusert trekk på grunn av svært vanskelig økonomi, er det Husbanken som kan gjøre det.\n- Under 63 kr etterbetales ikke. Under ett rettsgebyr kreves ikke tilbake.'],
 'Veilederen 3.7 og 3.8; bustøttelova § 10; forskrift om bostøtte § 14', A + 'ny-beregning-og-etterkontroll/'),

# ---------- ANNET ----------
('annet', 'Fullmakt, verge og fremtidsfullmakt', 'fullmakt verge fremtidsfullmakt hb 9.s.53 statsforvalteren vergemal.no',
 ['- Vergefullmakt: utstedt av Statsforvalteren og må omfatte «Husbanken – Bostøtte». Verifiser på vergemal.no med etternavn og koden i fullmakten. Mangler bostøtte, kryss av for mangelfull digital fullmakt. Saken blir journalført, og vergen får brev. Kommer ikke oppdatert fullmakt, slettes saken etter 3 måneder (rapport R13).\n- Vanlig fullmakt: skjema HB 9.S.53 med kopi av legitimasjon som viser søkers underskrift. Gjelder inntil ett år.\n- Fremtidsfullmakt: må gjelde økonomiske forhold og ha attest fra Statsforvalteren om at den er stadfestet.',
  'Sender søker selv inn underskrevet søknad, skal du ikke registrere verge, selv om søker har verge i Folkeregisteret. Fullmakter leveres på papir.'],
 'Veilederen 2.6; BOL 2.5.5', S + 'om-vanlig-fullmakt,-verge--og-fremtidsfullmakt/'),

('annet', 'Søker har ikke bankkonto', 'bankkonto kontonummer betalingskort dfø',
 ['Bostøtten utbetales da med betalingskort fra Direktoratet for forvaltning og økonomistyring (DFØ). Kortet sendes rekommandert, og PIN-koden kommer i vanlig post. Spørsmål om kortet går til DFØ på telefon 40 40 98 20.'],
 'Veilederen 2.9', S + 'beregning-og-utbetaling/'),

('annet', 'Transport av bostøtte til kommunen', 'transport samtykke hb 9.s.30 utbetales til kommunen sosialhjelp',
 ['Bostøtten kan utbetales til kommunen når søker har gitt skriftlig, frivillig og informert samtykke, og kommunen dekker boutgiftene for samme periode. Bruk HB 9.S.30 Avtale om utbetaling av bostøtte. Samtykket kan trekkes tilbake når som helst.',
  'Transport kan ikke brukes til å dekke gammel husleierestanse. Kommunen sender månedlig avregning, og har søker fått mer i bostøtte enn i kommunal støtte, utbetales differansen til søker.',
  'Lørenskog bruker ikke transport av bostøtte i dag. Det er aktuelt der kommunen dekker boutgiftene, for eksempel når Nav gir økonomisk sosialhjelp til husleien. Husbanken skriver at kommunen da kan utbetale full sosialhjelp og få bostøtten utbetalt til seg.'],
 'Veilederen 3.9; bustøttelova § 9', A + 'transport-av-bostotte/'),

('annet', 'Hva kan vi gi ut til Nav og andre?', 'taushetsplikt utlevering nav sosialtjeneste opplysninger paragraf 12',
 ['Nav og andre kommunale instanser som trenger det i sin saksbehandling, kan få vite om personen får bostøtte og hvor mye. De må oppgi hvilken hjemmel de har. Andre opplysninger i saken, for eksempel at søker har uføretrygd, kan ikke gis ut. Fullstendige lister over mottakere skal ikke gis ut. De må be om opplysninger i hver enkelt sak.',
  'Bipersoner og søkers ektefelle er ikke part i saken og kan ikke få opplysninger uten at søker samtykker.'],
 'Veilederen 1.5 og 2.1; forskrift om bostøtte § 12', V + 'formaal-organisering-taushetsplikt-og-bostottetilgang/utlevering-av-opplysninger-fra-bostotteregistre-og---soknader/'),

('annet', 'Vedtakskoder', 'vedtakskode v48 v09 v05 v11 v04 v02 v03 avslag',
 ['Avslag i prioritert rekkefølge:',
  '- V48: noen i husstanden er ikke bosatt på søknadsadressen\n- V09: manglende opplysninger\n- V05: ikke registrert i Folkeregisteret på situasjonsdato\n- V11: hovedperson er død\n- V04: boligen er utenfor ordningen\n- V02: ingen støtteberettigede\n- V03: for høy inntekt i forhold til boutgiftene'],
 'Veilederen kapittel 7', V + 'oversikt-over-vedtakskoder/'),

('annet', 'Kontakt med Husbanken', 'husbanken kontakt e-post telefon sikker post',
 ['Ring bostøttetelefonen, eller send vanlig e-post uten personopplysninger (bruk ID-nummeret på saken). Kontaktinformasjon finner du også i bostøttesystemet.',
  'Lørenskog bruker Husbankens brukerservice for kommuner, bostøttetelefonen: 22 96 18 81.'],
 'Veilederen kapittel 8; BOL 2.5.5', V + 'dialog-med-husbanken/'),

('annet', 'Bostøttehjelperen (KI i bostøttesystemet)', 'bostøttehjelperen ki kunstig intelligens chatbot',
 ['Svarene er ikke fasit. Kontroller mot veilederen før du bruker dem i en sak.',
  '- Skriv aldri personopplysninger, heller ikke opplysninger som kan knyttes til en bestemt søker.\n- Lim ikke inn vedtak, dokumenter eller utklipp fra saker.\n- Spør generelt.'],
 'BOL 2.5.5', ''),

('annet', 'Arkivering', 'arkiv arkivere papir dokumentasjon ettersendt',
 ['Kommunen skal arkivere alle dokumenter søker sender til kommunen, på papir og digitalt. Har kommunen etterlyst dokumentasjon, eller søker har ettersendt på papir, last den også opp i bostøttesystemet.',
  'Lørenskog legger ikke bostøttesaker i Websak. Dokumentasjon som kommer inn på papir eller e-post, lastes opp i bostøttesystemet. Papirsøknader oppbevares inntil videre lokalt på Boligkontoret.'],
 'Veilederen kapittel 4; BOL 2.5.5', V + 'arkivering-og-kassasjon/'),
]

import compilo as _c
Q = [(g, sp, so, [_c.lenk(a) for a in sv], _c.lenk(k), u) for (g, sp, so, sv, k, u) in Q]
