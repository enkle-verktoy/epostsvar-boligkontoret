# Oppslag: enkeltvedtak om boligbistand etter boligsosial lov.
# Utkast 9.12.2026. [Gule felt] er ikke avklart for Lørenskog ennå.
# Format: [lenketekst](url), linjer som starter med "- " blir punktliste.
import data
import compilo as _c
INT = data.INT

LOV = 'https://lovdata.no/lov/2022-12-20-131'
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
('lov', 'Hvilken lov gjelder?', 'boligsosial lov lov om kommunenes ansvar på det boligsosiale feltet',
 ['[Lov om kommunenes ansvar på det boligsosiale feltet](%s) (boligsosial lov) gjelder fra 1. juli 2023. Den har to hoveddeler: kommunens ansvar for organisering og planlegging (§ 5), og plikten til å gi individuelt tilpasset bistand (§ 6) med regler om vedtak og klage (§ 7).' % LOV],
 'Boligsosial lov §§ 5 til 7', LOV),
('lov', 'Hva er plikten etter § 6?', 'individuelt tilpasset bistand vanskeligstilt plikt',
 ['Kommunen skal gi individuelt tilpasset bistand til personer som er vanskeligstilte på boligmarkedet, slik at de kan skaffe seg eller beholde en egnet bolig. Plikten gjelder alle som oppholder seg i kommunen.',
  'Bistanden kan være råd og veiledning eller mer praktisk hjelp. Plikten gjelder også når noen trenger særlig tilpasning av boligen, for eksempel på grunn av funksjonsnedsettelse eller alder.'],
 'Boligsosial lov § 6', LOV),
('lov', 'Hva er ikke et vedtak etter boligsosial lov?', 'kommunal bolig tildeling retningslinjer',
 ['Tildeling av kommunal bolig skjer ikke etter boligsosial lov, men etter kommunens retningslinjer for tildeling. Søknad om kommunal bolig er et eget spor og erstatter ikke søknad om boligbistand.'],
 'Statsforvalteren i Vestland; veiledningskort boligbistand', SF_VESTLAND),

('anmodning', 'Må det komme en skriftlig søknad?', 'søknad muntlig anmodning formkrav',
 ['Nei. Når noen ved søknad eller på annen måte ber om bistand, skal kommunen ta stilling til om personen er vanskeligstilt på boligmarkedet. Det er ingen formkrav: også muntlige henvendelser og henvendelser formidlet gjennom andre tjenester skal behandles.',
  'Ber noen tydelig om hjelp, skal henvendelsen tas imot og vurderes, også når de ikke har prøvd selv i tre uker. Egeninnsatsen er en del av vurderingen, ikke en sperre mot å søke.'],
 'Boligsosial lov § 7 første ledd; veiledningskort boligbistand', INT['veiledningskort']),
('anmodning', 'Hva skjer med en henvendelse på e-post eller telefon?', 'e-post telefon journalføre kobo',
 ['Gir henvendelsen uttrykk for at personen ber om hjelp til å skaffe eller beholde bolig, skal den journalføres og vurderes. Registrer den som boligbistandssak i KOBO.',
  'Gjelder det bare spørsmål om hvor man finner bolig, gis generell veiledning først, med [boligloggen](%s).' % INT['boliglogg']],
 'Veiledningskort boligbistand; BOL 2.1.4', R214),

('vurdering', 'Hva skal vurderes?', 'vurdering vanskeligstilt egnet bolig målgruppe',
 ['- Er personen vanskeligstilt på boligmarkedet?\n- Hva trenger personen hjelp til: å skaffe eller å beholde en egnet bolig?\n- Hvilken bistand er nødvendig og tilpasset situasjonen?\n- Hva har personen prøvd selv (boliglogg, avslag, visninger)?',
  'Skillet mot sosialtjenesteloven (Nav) og helse- og omsorgstjenesteloven må vurderes i hver sak.'],
 'Boligsosial lov §§ 6 og 7; Statsforvalteren', LOV),
('vurdering', 'Innhenting av opplysninger og samtykke', 'samtykke opplysninger dokumentasjon',
 ['Samtykke er frivillig. Uten samtykke behandles søknaden likevel, men søker må kanskje skaffe mer dokumentasjon selv. Muntlige opplysninger som har betydning for saken, skal noteres (forvaltningsloven § 11 d).'],
 'Veiledningskort boligbistand; forvaltningsloven § 11 d', INT['veiledningskort']),

('vedtak', 'Når skal det fattes enkeltvedtak?', 'enkeltvedtak innvilge avslå',
 ['En avgjørelse om å gi eller avslå bistand er et enkeltvedtak. Både innvilgelse og avslag skal altså gis som vedtak.'],
 'Boligsosial lov § 7', LOV),
('vedtak', 'Hva skal vedtaket inneholde?', 'begrunnelse innhold vedtak mal',
 ['- Hvilke regler vedtaket bygger på\n- De faktiske forholdene som er lagt til grunn\n- Hvilke hensyn som har vært avgjørende\n- Ved innvilgelse: hovedinnholdet i bistanden som skal gis\n- Informasjon om klagerett, klagefrist og hvor klagen sendes',
  'Vedtaksmal i Lørenskog: [ikke avklart]'],
 'Boligsosial lov § 7; forvaltningsloven §§ 24 og 25', LOV),
('vedtak', 'Hvem fatter vedtaket, og hvem følger opp?', 'vedtaksmyndighet nav boveileder markedskontakt',
 ['Søknaden behandles i KOBO. Ved vedtak om boligbistand bistår boveiledere i Nav, og markedskontakten på Boligkontoret bistår brukere med vedtak. Booppfølgere i Nav følger opp dem som bor på midlertidig botilbud.',
  'Hvem som fatter vedtaket: [ikke avklart]'],
 'Veiledningskort boligbistand', INT['veiledningskort']),

('klage', 'Hvem er klageinstans?', 'klage statsforvalteren klagefrist',
 ['Statsforvalteren er klageinstans. Forvaltningslovens regler om klage gjelder, med klagefrist på tre uker fra vedtaket er mottatt. Kommunen vurderer klagen først og kan endre vedtaket selv; blir det stående, sendes klagen til Statsforvalteren.'],
 'Boligsosial lov § 7; forvaltningsloven kapittel VI', LOV),

('praksis', 'Slik er saksgangen hos oss', 'saksgang veiledningskort søknad nav kobo',
 ['- Generell veiledning først\n- Egeninnsats i minst tre uker (unntak: under én måned til de står uten bolig, eller de ber tydelig om hjelp)\n- Søknad med dokumentasjon, sendt til Nav Lørenskog\n- Vurdering og vedtak, behandlet i KOBO',
  'Se [veiledningskortet](%s) og BOL 2.1.4.' % INT['veiledningskort']],
 'Veiledningskort boligbistand; BOL 2.1.4', R214),
('praksis', 'Hva vi ikke gjør', 'henvisning gosys teams',
 ['Det gamle henvisningsskjemaet er gått ut. Vi sender ikke interne henvisninger, Gosys-oppgaver eller Teams-meldinger. Brukeren søker selv, eventuelt sammen med veileder i Nav.'],
 'Veiledningskort boligbistand', INT['veiledningskort']),
]

Q = [(g, sp, so, [_c.lenk(a) for a in sv], _c.lenk(k), u) for (g, sp, so, sv, k, u) in Q]
