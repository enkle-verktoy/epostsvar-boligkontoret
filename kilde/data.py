# Tekstbank e-postsvar Boligkontoret. Kilde for både appen og Word-versjonen.
# Format i tekst: [lenketekst](url) = lenke, [Gult felt] = fylles ut, linjer som starter med "- " = punktliste.

K = 'https://www.lorenskog.kommune.no/tjenester/helse-omsorg-og-sosiale-tjenester/bolig-og-sosiale-tjenester/bolig/'
import compilo as _cmp
import bostotte_grenser as _g
_cd = _cmp.doc
L = {
 'hb_skjema9s01': 'https://nedlasting.husbanken.no/Filer/9s01.pdf',
 'hb_skjemaer': 'https://www.husbanken.no/person/bostotte/skjemaer/',
 'flytte': 'https://www.skatteetaten.no/flytte/',
 'kb': K + 'kommunale-boliger/soke-kommunal-bolig/',
 'kobo': 'https://kommunalbolig.husbanken.no/?behandlingsansvarlig=842566142',
 'papir': 'https://www.lorenskog.kommune.no/Handlers/Skjema.ashx?skjemaid=217&MId1=30038',
 'retn_kb': 'https://www.lorenskog.kommune.no/_f/p71/iaba46867-c2f0-4146-a35f-4ec2bec5909a/retningslinjer-kommunal-bolig.pdf',
 'husleie': K + 'kommunale-boliger/husleie/',
 'kontrakt': K + 'kommunale-boliger/leiekontrakt/',
 'praktisk': K + 'kommunale-boliger/praktisk-hjelp-med-kommunal-bolig/',
 'klager': K + 'kommunale-boliger/klager-og-tilbakemeldinger/',
 'husorden': K + 'kommunale-boliger/husordensregler/',
 'bostotte_k': K + 'bostotte-og-okonomisk-hjelp/',
 'startlan_k': K + 'startlan/',
 'vanskelig': K + 'hjelp-til-vanskeligstilte-pa-boligmarkedet/',
 'veien': K + 'veien-til-en-bolig-som-passer-deg/',
 'veiviser': K + 'veien-til-en-bolig-som-passer-deg/veien-til-en-bolig-som-passer-deg/',
 'sl_vurdering': K + 'veien-til-en-bolig-som-passer-deg/hva-vurderer-vi-nar-du-soker-startlan/',
 'budsjett_buffer': K + 'veien-til-en-bolig-som-passer-deg/budsjett-og-buffer/',
 'gjeld_k': K + 'veien-til-en-bolig-som-passer-deg/gjeld-derfor-lonner-det-seg-a-betale/',
 'forbruksbudsjett': 'https://www.lorenskog.kommune.no/forbruksbudsjett',
 'boliglogg_web': 'https://www.lorenskog.kommune.no/boliglogg',
 'hb_sl': 'https://www.husbanken.no/person/startlaan/soke-startlaan-og-tilskudd/',
 'hb_lanevelger': 'https://www.husbanken.no/person/startlaan/lanevelger',
 'retn_sl': 'https://www.lorenskog.kommune.no/_f/p71/ief5489e7-ecc9-4019-91ef-370eb1ed8cd3/retningslinjer-for-behandling-av-startlan-og-tilskudd-i-lorenskog-kommune.pdf',
 'hb_bs': 'https://www.husbanken.no/person/bostotte/',
 'hb_kalk': 'https://tjenester.husbanken.no/bostotte-kalkulator/',
 'hb_logginn': 'https://www.husbanken.no/person/logg-inn/',
 'hb_endring': 'https://www.husbanken.no/person/bostotte/meld-fra-om-endringer/',
 'hb_aldersvennlig': 'https://www.husbanken.no/person/tilskudd-til-oppgradering-av-bolig/',
 'hb_lan': 'https://www.husbanken.no/person/lan-fra-husbanken/',
 'hb_klage': 'https://www.husbanken.no/person/bostotte/klage/',
 'hb_utbet': 'https://www.husbanken.no/person/bostotte/utbetalingsdatoer/',
 'hb_skjema': 'https://www.husbanken.no/person/bostotte/skjemaer/',
 'hb_sprak': 'https://www.husbanken.no/kommune/bostotte/informasjonsmateriell-bostotte/',
 'nav_ikkebolig': 'https://www.nav.no/ikke-bolig',
 'nav_lor': 'https://www.nav.no/kontor/nav-lorenskog',
 'nav_sos': 'https://www.nav.no/sosiale-tjenester',
 'minside': 'https://www.lorenskog.kommune.no/min-side/',
 'faktinfo': 'https://www.lorenskog.kommune.no/tjenester/kultur-idrett-og-fritid/fakturainformasjon/',
 'husdyr': 'https://www.lorenskog.kommune.no/_f/p71/i64c9810f-bfa4-4fcd-90f4-5170d5a49ec6/soknad-om-husdyr.pdf',
 'domstol': 'https://www.domstol.no/no/dodsfall-arv-og-skifte/ofte-stilte-sporsmal/',
 'fhi_veggedyr': 'https://www.fhi.no/nettpub/skadedyrveilederen/veggedyr-og-andre-teger/veggedyr/',
}
C = lambda i: f'https://x09.ksx.no/system.php?item={i}&ok=pjzhfvtb2rn0d8w'
SP = 'https://lorenskogkommune.sharepoint.com/sites/KIS-Eiendomsforvaltning/Delte%20dokumenter/Boligkontoret_/Skjemaer%20og%20s%C3%B8knader/Boligbistand/'
INT = {
 'skjema_bb': SP + 'S%C3%B8knad%20boligbistand.pdf?web=1',
 'boliglogg': SP + 'Boliglogg.pdf?web=1',
 'husleietak': SP + 'Husleietak%20og%20boligtyper.docx?web=1',
 'veiledningskort': SP + 'Veiledningskort%20boligbistand.docx?web=1',
 'boligark': 'https://lorenskogkommune.sharepoint.com/sites/KIS-Eiendomsforvaltning/Delte%20dokumenter/Forms/AllItems.aspx?id=%2Fsites%2FKIS%2DEiendomsforvaltning%2FDelte%20dokumenter%2FBoligkontoret%5F%2FBoligforvaltning%2FInnflyttinger%20og%20utflyttinger%2FInnflyttingsmappe%20%28maler%20og%20utskrift%29%2F3%20Boligark',
 'innflyttingsmappe': 'https://lorenskogkommune.sharepoint.com/sites/KIS-Eiendomsforvaltning/Delte%20dokumenter/Forms/AllItems.aspx?id=%2Fsites%2FKIS%2DEiendomsforvaltning%2FDelte%20dokumenter%2FBoligkontoret%5F%2FBoligforvaltning%2FInnflyttinger%20og%20utflyttinger%2FInnflyttingsmappe%20%28maler%20og%20utskrift%29',
 'husleiepriser': 'https://lorenskogkommune.sharepoint.com/:x:/r/sites/KIS-Eiendomsforvaltning/Delte%20dokumenter/Boligkontoret_/Kontraktsforvaltning/Husleiepriser.xlsx?web=1',
 'boligark_oppskrift': 'https://lorenskogkommune.sharepoint.com/:w:/r/sites/KIS-Eiendomsforvaltning/Delte%20dokumenter/Boligkontoret_/Boligforvaltning/Innflyttinger%20og%20utflyttinger/Innflyttingsmappe%20%28maler%20og%20utskrift%29/Kildefiler%20%28redigerbare%29/Slik%20oppdaterer%20du%20boligarkene.docx?web=1',
 'boligark_resepsjon': 'https://lorenskogkommune.sharepoint.com/:b:/s/KIS-Eiendomsforvaltning/IQCP2GLnWHCdR7qYuEGGAieTAVAGrqCTnmZXZRDXE4AhspY',
 'kjernehefte': 'https://lorenskogkommune.sharepoint.com/sites/KIS-Eiendomsforvaltning/Delte%20dokumenter/Forms/AllItems.aspx?id=%2Fsites%2FKIS%2DEiendomsforvaltning%2FDelte%20dokumenter%2FBoligkontoret%5F%2FBoligforvaltning%2FInnflyttinger%20og%20utflyttinger%2FInnflyttingsmappe%20%28maler%20og%20utskrift%29%2F1%20Kjernehefte%2Epdf&parent=%2Fsites%2FKIS%2DEiendomsforvaltning%2FDelte%20dokumenter%2FBoligkontoret%5F%2FBoligforvaltning%2FInnflyttinger%20og%20utflyttinger%2FInnflyttingsmappe%20%28maler%20og%20utskrift%29',
}
TLF = 'telefon 67 49 50 41 (hverdager kl. 10.00 til 14.00)'
VAKT = 'Bygg- og eiendomsvakt på telefon 91 30 11 89'


SL_VILKAR = [
  ('Bor ikke i Lørenskog', 'Lørenskog kommune har som hovedregel krav om at du er bosatt i Lørenskog og har bodd her i minst ett år. Det kan gjøres unntak når du har sterk tilknytning til Lørenskog, for eksempel fast arbeid her. Vi anbefaler at du søker startlån i kommunen der du bor. Det du kan lese på våre sider om hva vi vurderer og om budsjett, kan likevel være nyttig uansett hvilken kommune du søker i.'),
  ('Har bodd i Lørenskog under ett år', 'Lørenskog kommune har som hovedregel krav om at du har bodd i kommunen i minst ett år. Det kan gjøres unntak når du har sterk tilknytning til kommunen, for eksempel fordi du har bodd her tidligere, har nettverk her som du er avhengig av, eller har fast arbeid i kommunen. Det kan også gjøres unntak når det haster å få en trygg og stabil bosituasjon. Ønsket om å bo i Lørenskog er ikke i seg selv grunnlag for unntak. Det vurderes når søknaden behandles.'),
  ('Vil kjøpe bolig utenfor Lørenskog', 'Som hovedregel gir Lørenskog kommune startlån til kjøp av bolig i Lørenskog. Vurderer du å kjøpe bolig i en annen kommune, anbefaler vi at du leser om startlån på den kommunens nettside eller tar kontakt med kommunen. Mange kommuner har krav om at du har bodd der en viss tid før du kan få startlån eller tilskudd, så det er lurt å sjekke hvilke krav som gjelder.'),
  ('Ser ikke ut til å ha fast og varig inntekt', 'Ut fra det du skriver, kan det se ut som du ikke har fast og varig inntekt i dag. Det er et vilkår at du kan betjene lånet over tid. Du kan likevel søke, og da vurderer vi hele situasjonen din.'),
  ('Mottar uføretrygd', 'Uføretrygd er en fast og varig inntekt, og det kan gjøre at du er i målgruppen for startlån. Kommunen må i tillegg vurdere om du kan betale lånet hver måned over mange år, og fortsatt ha nok å leve av. Det kalles betjeningsevne.'),
  ('Lengre nedbetalingstid', 'Nedbetalingstiden er vanligvis 30 til 40 år. Har du varig lav inntekt, kan nedbetalingstiden i noen tilfeller forlenges, slik at du betaler mindre hver måned. Det vurderer vi når vi behandler søknaden, og før vi vurderer tilskudd.'),
  ('Ønsker møte før søknad', 'Vi anbefaler at du søker først. Med søknaden og dokumentasjonen har vi et godt grunnlag for å vurdere saken. Når vi har fått søknaden, tar vi kontakt med deg, enten for å be om mer informasjon eller for å avtale en samtale hvis det trengs.'),
  ('Ser ut til å kunne få lån i bank, eventuelt etter mer sparing', 'Ut fra det du skriver, kan det se ut som du kan få boliglån i vanlig bank, eventuelt etter noe mer sparing. Vi anbefaler at du fortsetter å spare og tar kontakt med banken for å få vurdert boliglån. Gir banken avslag eller et lån som ikke er stort nok til en nøktern og egnet bolig, kan du søke startlån og legge ved svaret fra banken.'),
  ('Student eller ung i etableringsfasen', 'Studenter og unge i etableringsfasen er som regel ikke i målgruppen for startlån, fordi mange vil kunne få lån i vanlig bank når de er ferdig utdannet og har fast inntekt. Som student kan du ha muligheter gjennom Lånekassen og studentboliger ved utdanningsstedet ditt.'),
  ('Har gjeld', 'Har du gjeld, anbefaler vi at du betaler ned den før du eventuelt søker startlån. Du kan få gratis råd hos Navs økonomi- og gjeldsrådgivning på telefon 55 55 33 39.'),
]

GRUPPER = [
 ('kb', 'Kommunal bolig'),
 ('hjelp', 'Hjelp til bolig og akutte situasjoner'),
 ('sl', 'Startlån'),
 ('bs', 'Bostøtte'),
 ('leie', 'Leietakere i kommunal bolig'),
 ('annet', 'Annet'),
]

# Hver modul: id, gruppe, tittel, sok (søkeord), tekst (avsnitt), valg (tilleggsavsnitt som kan krysses av), pass (intern merknad), kilde
M = [
# ---------------- KOMMUNAL BOLIG ----------------
{'id': 'kb-soke', 'g': 'kb', 'tittel': 'Hvordan søke kommunal bolig', 'sok': 'søke søknad kobo papir skjema bankid kommunal bolig leilighet bolig hvordan',
 'tekst': [
  'Kommunal bolig er et tilbud til deg som ikke klarer å skaffe deg en egnet bolig selv eller med annen offentlig hjelp. For å søke må du være over 18 år og som hovedregel ha bodd i Lørenskog de siste tre årene. Du må også ha prøvd å finne bolig selv.',
  'Du finner vilkårene og søknaden på kommunens side [Søke kommunal bolig](%s). Du søker enklest digitalt i [KOBO](%s).' % (L['kb'], L['kobo']) + ' Har du ikke BankID, kan du bruke papirskjemaet på samme side og sende det med dokumentasjon til Lørenskog kommune v/Boligkontoret, postboks 304, 1471 Lørenskog.',
  'Vedtak fattes av Nav eller Tildelingskontoret. Får du innvilget kommunal bolig og det ikke finnes en ledig bolig som passer, settes du på venteliste. Vi kontakter deg når vi har en bolig.',
 ],
 'valg': [
  ('Spør om ventetid', 'Vi kan ikke si hvor lang ventetiden blir. Det kommer an på når en bolig som passer for husstanden blir ledig. Boligene fordeles etter en samlet vurdering, der ventetid er ett av momentene.'),
  ('Har ikke prøvd det private markedet', 'Kommunal bolig er ment for dem som ikke klarer å skaffe bolig selv. Vi anbefaler at du leter etter bolig på det private leiemarkedet mens du venter på svar. Har du lav inntekt og høye boutgifter, kan du ha rett til [bostøtte fra Husbanken](%s). Du kan sjekke om du kan få bostøtte i [bostøttekalkulatoren](%s), og søke på [husbanken.no](%s).' % (L['hb_bs'], L['hb_kalk'], L['hb_bs'])),
 ],
 'pass': 'Kommunal bolig er ikke lovpålagt. Ikke lov bolig eller si noe om utfallet. Vedtak fattes av Nav eller Tildelingskontoret; Boligkontoret er kontaktpunkt. Ber personen om mer hjelp mens de venter, se «Hjelp til å finne bolig selv». Søknad om kommunal bolig er et eget spor og erstatter ikke søknad om boligbistand (veiledningskortet). Kommunal bolig løser ikke et akutt behov: ved akutt behov er det Nav (midlertidig botilbud) og boligbistand som gjelder, og «Hvordan søke kommunal bolig» krysses ikke av.',
 'kilde': 'BOL 3.1.1 «Søke kommunal bolig»; kommunens nettside «Søke kommunal bolig»; retningslinjer for tildeling punkt 2, 6.1 og 7.4; BOL 2.1.1.'},

{'id': 'kb-botid', 'g': 'kb', 'tittel': 'Bor ikke i Lørenskog / kort botid', 'sok': 'flytte botid tre år unntak bor i annen kommune flyttet nylig tilknytning',
 'tekst': [
  {'t': 'Som hovedregel må du ha bodd i Lørenskog de siste tre årene for å få kommunal bolig. Les gjerne mer på kommunens side [Søke kommunal bolig](%s).' % L['kb'], 'utenom': 'kb-soke'},
  'Det kan gjøres unntak fra hovedregelen ved spesielle forhold. Det vurderes når en søknad behandles, og vi kan ikke gi en forhåndsvurdering på e-post. Det er også lang ventetid på kommunal bolig, selv for dem som har bodd her i mange år.',
  'Planlegger du å flytte til Lørenskog, bør du derfor regne med å skaffe bolig selv, enten ved å leie på det private markedet eller ved å kjøpe. Har du lav inntekt og høye boutgifter, kan du ha rett til [bostøtte fra Husbanken](%s). Du kan sjekke om du kan få bostøtte i [bostøttekalkulatoren](%s), og søke på [husbanken.no](%s).' % (L['hb_bs'], L['hb_kalk'], L['hb_bs']),
 ],
 'valg': [
  ('Akutt bosituasjon der de bor nå', 'Står du i fare for å miste boligen der du bor nå, er det kommunen og Nav-kontoret der du bor, som kan hjelpe deg.'),
  ('Spør også om startlån', 'Startlån er for deg som har langvarige problemer med å få lån i vanlig bank. Vi ser på om du er i målgruppen, om du har spart det du har hatt mulighet til, og om du kan betjene lånet over tid og fortsatt ha nok å leve av. Hos Husbanken kan du lese mer om [hvem startlån passer for, og hvordan du søker](%s).\n\nSom hovedregel må du ha bodd i Lørenskog i minst ett år for å få startlån fra oss. Det kan gjøres unntak når du har sterk tilknytning til kommunen, for eksempel fast arbeid her, og det vurderes når søknaden behandles. Bor du i en annen kommune, anbefaler vi at du søker startlån der. Les gjerne mer på kommunens side om [startlån](%s).' % (L['hb_sl'], L['startlan_k'])),
 ],
 'pass': 'Skriv ikke «selvsagt» og ikke at kommunen prioriterer «våre egne innbyggere». Hovedregelen om botid står på kommunens side «Søke kommunal bolig» og i retningslinjene (punkt 2). Vis til nettsiden; retningslinjene trenger ikke lenkes i svaret. Krysser du også av for «Hvordan søke kommunal bolig», faller første avsnitt bort, fordi botid og lenke står der. Skriv «du», ikke «man».',
 'kilde': 'Retningslinjer for tildeling punkt 2 og 2.7; BOL 2.1.1; boligsosial lov § 3 (kommunen der personen oppholder seg).'},

{'id': 'kb-status', 'g': 'kb', 'tittel': 'Status på søknad og venteliste', 'sok': 'status venteliste vedtak når ventetid hvor lenge kø ventelisten får jeg',
 'tekst': [
  'Har du søkt digitalt, kan du følge saken din og sende meldinger til saksbehandler i [Din søknad hos Husbanken](https://www.husbanken.no/person/).',
  'Har du fått vedtak om kommunal bolig, står du på venteliste. Vi kontakter deg når vi har en bolig som passer for deg. Vi kan ikke si når det blir.',
 ],
 'valg': [
  ('Har ikke fått vedtak ennå', 'Søknaden behandles av Nav eller Tildelingskontoret. Har du spørsmål om behandlingen, kan du sende en melding til saksbehandler i søknaden.'),
  ('Endring i situasjonen', 'Har situasjonen din endret seg siden du søkte, for eksempel inntekt, husstand eller helse, bør du sende oppdaterte opplysninger i søknaden.'),
 ],
 'pass': 'Ikke si noe om plass på ventelisten eller hvem som får bolig først. Tildeling skjer i tildelingsmøtet etter en samlet vurdering.',
 'kilde': 'Kommunens nettside «Søke kommunal bolig»; BOL 2.1.1.'},

{'id': 'kb-ja', 'g': 'kb', 'tittel': 'Takker ja til tilbud om bolig', 'sok': 'takker ja tilbud bolig innflytting kontrakt tildelt tildeling innflyttingsrutine innflyttingsmappe nøkkelutlevering',
 'tekst': [
  'Takk for svaret. Vi har registrert at du takker ja til boligen i [adresse]. Vi tar kontakt for å avtale signering av leiekontrakt og innflytting.',
 ],
 'valg': [
  ('Innboforsikring', 'Du må ha innboforsikring når leieforholdet starter. Det er et krav i leiekontrakten. Innboforsikringen gir deg erstatning for det du eier, som møbler, klær og elektronikk, hvis det skjer en brann eller vannskade, også når skaden kommer fra en nabo. Vi anbefaler at du sammenligner priser og tegner forsikringen allerede nå, slik at den gjelder fra den dagen du får nøklene. Sørg for at den også dekker skadedyr.'),
  ('Borettslag godkjenner ny beboer', 'Boligen ligger i et borettslag. Når noen flytter inn i et borettslag, må styret godkjenne den nye beboeren. Det sørger vi for, og du trenger ikke gjøre noe. Styret kan bruke opptil en måned på å svare, så innflyttingsdatoen avhenger av når godkjenningen er på plass. Vi gir deg beskjed så snart vi vet datoen.'),
  ('Husleie og bostøtte', 'Husleien er [beløp] kroner i måneden. Har du lav inntekt, kan du ha rett til [bostøtte fra Husbanken](%s). Du kan sjekke om du kan få bostøtte i [bostøttekalkulatoren](%s), og søke på [husbanken.no](%s).\n\nFør du kan søke bostøtte for den nye boligen, må adressen være registrert i Folkeregisteret. Når du søker bostøtte, kommer adressen du er registrert på, opp automatisk. Meld derfor flytting på [skatteetaten.no](%s) så snart du vet innflyttingsdatoen, og oppgi den datoen i flyttemeldingen. Du kan melde flytting tidligst 31 dager før du flytter. Det tar ofte et par uker før den nye adressen er registrert.' % (L['hb_bs'], L['hb_kalk'], L['hb_bs'], L['flytte'])),
  ('Strøm', 'Du må selv bestille strøm til boligen fra innflyttingsdagen. Er strøm ikke bestilt innen en uke etter innflytting, melder vi boligen inn på pliktstrøm hos Elvia.'),
 ],
 'pass': 'Ved innflytting åpnes stoppekranen, og leietaker skal få vist hvor den er og hvordan den brukes (BOL 2.2.1). Husleien for boligen finner du i [Husleiepriser](%s) (internt). Sjekk dato for innflytting og om boligen ligger i borettslag før du svarer.' % INT['husleiepriser'] + ' Følg innflyttingsrutinen BOL 2.2.2 Inn- og utflytting, og bruk [innflyttingsmappen](%s) (maler og utskrift) ved signering og innflytting.' % INT['innflyttingsmappe'],
 'kilde': 'BOL 2.1.1 (innsøking i borettslag); BOL 2.2.2; leiekontrakten (innboforsikring).'},

{'id': 'kb-fornye', 'g': 'kb', 'tittel': 'Fornye leiekontrakt', 'sok': 'fornye ny kontrakt utløp forlenge veien videre midlertidig treårig leie privat neste steg kontrakten går ut',
 'tekst': [
  'Ønsker du å bo videre etter at leiekontrakten går ut, må du søke om ny kontrakt. Gjør det i god tid, gjerne fire til seks måneder før kontrakten utløper, og senest tre måneder før.',
  'Du bruker vanlig [søknad om kommunal bolig i KOBO](%s) og krysser av for ny kontrakt. Les gjerne mer på [kommunens side om leiekontrakt](%s).' % (L['kobo'], L['kontrakt']),
 ],
 'valg': [
  ('Har fått varsel om utflytting', 'Har du fått varsel om utflytting fordi kontrakten ikke er fornyet, må du søke på nytt så raskt som mulig. Er ny kontrakt klar, må du signere den.'),
  ('Tenke på veien videre', 'Kommunal bolig er for de fleste et tilbud for en periode. Det er lurt å tenke på veien videre i god tid. For noen er det å leie privat, for andre å kjøpe med startlån. I [veiviseren «Veien til en bolig som passer deg»](%s) kan du svare på noen spørsmål og få forslag til neste steg.' % L['veiviser']),
 ],
 'pass': 'Fornyelse behandles av Nav eller Tildelingskontoret, ikke Boligkontoret. Se BOL 2.4.1.',
 'kilde': 'Kommunens nettside «Leiekontrakt»; BOL 2.4.1; BOL 3.1.1.'},

{'id': 'kb-bytte', 'g': 'kb', 'tittel': 'Bytte kommunal bolig', 'sok': 'bytte større mindre bolig trangt flere barn flytte til annen kommunal leilighet',
 'tekst': [
  'Har du behov for en større eller mindre bolig, kan du søke om å bytte. Du bruker vanlig [søknad om kommunal bolig i KOBO](%s), krysser av for bytte og skriver hvorfor du søker.' % L['kobo'],
  'Det er mangel på kommunale boliger, og det legges avgjørende vekt på om behovet ditt har endret seg så mye at boligen ikke lenger passer. Du får ikke automatisk større bolig når familien blir større, men vi gjør en individuell vurdering.',
 ],
 'valg': [],
 'pass': 'Ikke lov bytte. Bytte krever søknad (retningslinjene punkt 6.2).',
 'kilde': 'Kommunens nettside «Leiekontrakt»; BOL 2.1.1; BOL 3.1.1.'},

{'id': 'kb-klage', 'g': 'kb', 'tittel': 'Klage på vedtak om kommunal bolig', 'sok': 'klage avslag vedtak klagenemnd',
 'tekst': [
  'Du kan klage innen tre uker fra du fikk vedtaket. Klagen må være skriftlig og underskrevet. Skriv hvilket vedtak du klager på, hvilken endring du ønsker, og hvorfor. Legg gjerne ved nye opplysninger og dokumentasjon. Send klagen til Lørenskog kommune v/Boligkontoret, postboks 304, 1471 Lørenskog. Du kan også sende klagen på e-post til boligkontoret@lorenskog.kommune.no. Send ikke helseopplysninger på e-post.',
 ],
 'valg': [
  ('Klagen er mottatt', 'Vi har mottatt klagen din. Saken blir vurdert på nytt av den som fattet vedtaket. Hvis vedtaket blir stående, sendes klagen videre til kommunens klagenemnd, og du får beskjed om det.'),
 ],
 'pass': 'Journalfør klagen i Websak og sjekk at den kom inn innen fristen. Gi den til den som fattet vedtaket (Nav eller Tildelingskontoret). Se BOL 2.1.1.',
 'kilde': 'Kommunens nettside «Søke kommunal bolig»; BOL 2.1.1; forvaltningsloven §§ 28, 29 og 33.'},

# ---------------- HJELP OG AKUTT ----------------
{'id': 'hj-akutt', 'g': 'hjelp', 'tittel': 'Står uten sted å bo', 'sok': 'akutt uten bolig natt overnatting midlertidig hjemløs bostedsløs tak sove i nødbolig',
 'tekst': [
  'Har du ikke et sted å sove i natt, må du kontakte Nav Lørenskog med en gang. Nav har ansvaret for midlertidig overnatting. Les gjerne mer på [Har du ikke et sted å bo? (Nav)](%s) og [kontaktsiden til Nav Lørenskog](%s).' % (L['nav_ikkebolig'], L['nav_lor']),
 ],
 'valg': [
  ('Misfornøyd med hjelpen fra Nav', 'Vi forstår at det er tungt å stå uten fast bolig. Depositum og stønad til husleie er det Nav som avgjør, og det kan ikke vi endre. Fortell gjerne veilederen din i Nav hvordan situasjonen din er nå.', 'foran'),
  ('Barn i husstanden', 'Si fra til Nav at du har barn med deg.'),
  ('Videre hjelp til bolig', 'Når den akutte situasjonen er løst, kan du få hjelp til å finne en mer varig løsning. Kommunen kan gi råd og bistand til å skaffe bolig. Les gjerne mer på [kommunens side om hjelp til vanskeligstilte på boligmarkedet](%s).' % L['vanskelig']),
  ('Har vedtak om boligbistand: gitt beskjed til markedskontakt', 'Vi har gitt beskjed om henvendelsen din til markedskontakten vår, som tar kontakt med deg.'),
  ('Bor på midlertidig botilbud', 'Bor du på et midlertidig botilbud, har du en booppfølger i Nav som kan hjelpe deg videre med å finne bolig. Vet du ikke hvem det er, kan du spørre Nav Lørenskog.'),
 ],
 'pass': 'Kommunal bolig løser ikke et akutt behov: ved akutt behov er det Nav (midlertidig botilbud) og boligbistand som gjelder, og «Hvordan søke kommunal bolig» krysses ikke av. Ring personen hvis det er mulig. E-post alene er ikke nok når noen står uten sted å sove. Henvis til Nav samme dag og journalfør henvendelsen i KOBO. Hva innbyggere skal gjøre utenom Navs åpningstid, er ikke avklart (BOL 2.1.5). Underpunktet om markedskontakt brukes bare når personen allerede har vedtak om boligbistand. Markedskontakten bistår bare brukere med vedtak, og Boligkontoret henviser ikke nye henvendelser internt (veiledningskortet). Loggfør henvendelsen på boligbistandssaken i KOBO før du gir beskjed til markedskontakt.',
 'kilde': 'Kommunens nettside «Midlertidig botilbud»; BOL 2.1.5; sosialtjenesteloven § 27.'},

{'id': 'hj-miste', 'g': 'hjelp', 'tittel': 'Står i fare for å miste boligen', 'sok': 'utkastelse oppsigelse privat utleier miste bolig fravikelse kastet ut leiligheten husleierestanse namsmann',
 'tekst': [
  'Står du i fare for å miste boligen, bør du kontakte Nav Lørenskog så tidlig som mulig. Nav kan gi råd om økonomi og vurdere om du har rett til økonomisk hjelp. Se [sosiale tjenester hos Nav](%s).' % L['nav_sos'],
  'Kommunen kan også gi råd og bistand til å beholde boligen eller finne en ny. Les gjerne mer på [kommunens side om hjelp til vanskeligstilte på boligmarkedet](%s).' % L['vanskelig'],
 ],
 'valg': [
  ('Leietaker i kommunal bolig med restanse', 'Gjelder det ubetalt husleie til kommunen, ta kontakt med Nav så raskt som mulig. Har du spørsmål om hva du skylder, kan du ringe oss på %s.' % TLF),
  ('Har vedtak om boligbistand: gitt beskjed til markedskontakt', 'Vi har gitt beskjed om henvendelsen din til markedskontakten vår, som tar kontakt med deg.'),
 ],
 'pass': 'En e-post der noen ber om hjelp til å beholde bolig, er en henvendelse kommunen skal ta stilling til (boligsosial lov § 7). Journalfør som boligbistandssak i KOBO. Er det under én måned til husstanden står uten fast bolig, kan søknadsskjemaet gis med en gang: kryss av for «Hjelp til å finne bolig selv» og underpunktet om under én måned. Gjelder det kommunal bolig og heving, se BOL 2.3.6. Velg enten søknad (skjema og boliglogg) eller markedskontakt (har vedtak), ikke begge. Underpunktet om markedskontakt brukes bare når personen allerede har vedtak om boligbistand. Markedskontakten bistår bare brukere med vedtak, og Boligkontoret henviser ikke nye henvendelser internt (veiledningskortet). Loggfør henvendelsen på boligbistandssaken i KOBO før du gir beskjed til markedskontakt.',
 'kilde': 'Boligsosial lov §§ 4, 6 og 7; veiledningskort for boligbistand; BOL 2.1.4; BOL 2.3.6.'},

{'id': 'hj-finne', 'g': 'hjelp', 'tittel': 'Hjelp til å finne bolig selv (generell veiledning)', 'sok': 'boligbistand finne bolig privat leie finn depositum boliglogg markedskontakt veien videre neste steg veiviser leilighet utleier visning finn.no egeninnsats bostøtte',
 'tekst': [
  'Her er noen råd når du leter etter bolig selv:',
  '- Lag lagrede søk med varsel på Finn.no, og ta kontakt med utleiere så fort som mulig.\n- Får du økonomisk stønad fra Nav til husleien, må du avklare husleien med veilederen din før du skriver under leiekontrakt.\n- Depositum eller kommunal garanti søker du om hos Nav.\n- Du kan ha rett til [bostøtte fra Husbanken](%s) i den nye boligen. Sjekk det i [bostøttekalkulatoren](%s).\n- Sjekk at boligen har røykvarsler, slokkeutstyr og trygg rømningsvei når du er på visning.\n- Bruk nettverket ditt, og fortell at du leter.\n- Start [boligloggen](%s) med en gang. Skriv dato, annonse, hvem du har kontaktet, visninger og svaret du fikk. Loggen kan lagres som PDF eller sendes på e-post.\n- På kommunens nettside kan du svare på noen spørsmål i [veiviseren «Veien til en bolig som passer deg»](%s) og få forslag til neste steg.' % (L['hb_bs'], L['hb_kalk'], L['boliglogg_web'], L['veiviser']),
  {'t': 'Prøv å finne bolig selv i minst tre uker. Finner du ikke bolig i løpet av den tiden, kan du ta kontakt med oss igjen og sende med boligloggen.', 'utenom_valg': ['hj-finne:1', 'hj-finne:2']},
 ],
 'valg': [
  ('Misfornøyd med hjelpen fra Nav', 'Vi forstår at det er tungt å stå uten fast bolig. Depositum og stønad til husleie er det Nav som avgjør, og det kan ikke vi endre. Fortell gjerne veilederen din i Nav hvordan situasjonen din er nå.', 'foran'),
  ('Har prøvd i tre uker, under én måned til de står uten bolig, eller ber tydelig om hjelp', 'Du kan søke om hjelp til å skaffe bolig. Bruk det vedlagte skjemaet «Søknad om hjelp til å skaffe eller beholde bolig». Beskriv i punkt 8 i skjemaet hva du har gjort for å finne bolig, og legg ved boligloggen og eventuelle avslag. Har du søkt om kommunal bolig, er det en egen søknad, og den erstatter ikke denne. Send søknaden til Nav Lørenskog, Skårersletta 61, 1473 Lørenskog, merket «NAV – søknad om boligbistand».'),
  ('Har vedtak om boligbistand: gitt beskjed til markedskontakt', 'Vi har gitt beskjed om henvendelsen din til markedskontakten vår, som tar kontakt med deg.'),
  ('Hvor mye husleie kan jeg ha?', 'Klarer du husleien selv, bestemmer du hvor mye du vil betale. Sett gjerne opp et budsjett først. Trenger du stønad fra Nav til husleien, har Nav veiledende øvre grenser ut fra hvor stor husstanden er, og veilederen din i Nav må godkjenne husleien før du skriver under leiekontrakten. En rimeligere bolig som dekker behovet, er alltid å foretrekke.'),
  ('Bor på midlertidig botilbud', 'Bor du på et midlertidig botilbud, har du en booppfølger i Nav som kan hjelpe deg videre med å finne bolig. Vet du ikke hvem det er, kan du spørre Nav Lørenskog.'),
 ],
 'pass': 'Kommunal bolig løser ikke et akutt behov: ved akutt behov er det Nav (midlertidig botilbud) og boligbistand som gjelder, og «Hvordan søke kommunal bolig» krysses ikke av. Følg veiledningskortet: generell veiledning først, så egeninnsats i minst tre uker. Tipslisten lenker til den digitale [boligloggen](%s) på kommunens nettside; [PDF-versjonen](%s) kan legges ved for den som heller vil skrive for hånd. [Søknadsskjemaet](%s) gis først når de har prøvd i tre uker, når det er under én måned til de står uten bolig, eller når personen tydelig ber om hjelp og vil søke. Det er frivillig å gi samtykke i søknaden; uten samtykke behandles den likevel, men personen må kanskje skaffe mer dokumentasjon selv. Krysser du av for underpunktet, faller avsnittet om å prøve i tre uker bort. Vurder om tipslisten passer; slett den i Outlook hvis ikke. Etter boligsosial lov § 7 har en anmodning om bistand ingen formkrav, og egeninnsatsen er ingen sperre. Ikke send interne henvisninger. Journalfør henvendelsen som boligbistandssak i KOBO. Velg enten søknad (skjema og boliglogg) eller markedskontakt (har vedtak), ikke begge. Underpunktet om markedskontakt brukes bare når personen allerede har vedtak om boligbistand. Markedskontakten bistår bare brukere med vedtak, og Boligkontoret henviser ikke nye henvendelser internt (veiledningskortet). Loggfør henvendelsen på boligbistandssaken i KOBO før du gir beskjed til markedskontakt. Husleienivå: er personen økonomisk selvhjulpen, gjelder ikke husleietakene. Trengs stønad fra Nav, bruk tabellen [Husleietak og boligtyper](%s). Tallene er veiledende øvre grenser og gir ingen rett; gi ikke tilsagn, og vi kan ikke love at Nav gir stønad til en bestemt bolig (BOL 2.1.4). Se også [veiledningskortet](%s).' % (L['boliglogg_web'], INT['boliglogg'], INT['skjema_bb'], INT['husleietak'], INT['veiledningskort']),
 'kilde': 'Veiledningskort for boligbistand; BOL 2.1.4; BOL 3.1.1 «Hvem kan hjelpe meg mens jeg venter?».'},

# ---------------- STARTLÅN ----------------
{'id': 'hj-eldre', 'g': 'hjelp', 'tittel': 'Eldre: omsorgsbolig, sykehjem og planlegge boligen', 'sok': 'omsorgsbolig sykehjem sykehjemsplass langtidsopphold eldre pensjonist alderdom venteliste ventetid tildelingskontoret hjemmetjenester bo hjemme lengre planlegge rekkehus handicap rullator ergoterapeut hjelpemidler',
 'tekst': [
  'Takk for e-posten din.',
  'Omsorgsbolig og plass på sykehjem tildeles av Tildelingskontoret i Helse og omsorg etter søknad. Når de har fått søknaden, tar en fagkonsulent kontakt med deg for å få de opplysningene de trenger. Deretter gjør de en konkret vurdering av hvor stort og varig behovet for hjelp er, og om det trengs hjelp gjennom hele døgnet, før de fatter vedtak. Det finnes derfor ingen fast grense for hvor syk man må være, og vi kan ikke oppgi en fast ventetid.',
  'Du finner søknadsskjema og kontaktinformasjon på [Tildelingskontorets side](https://www.lorenskog.kommune.no/tjenester/helse-omsorg-og-sosiale-tjenester/tildelingskontoret/). Tildelingskontoret har telefon 67 93 46 01, hverdager kl. 10.00–14.00. Send ikke helseopplysninger på e-post.',
 ],
 'valg': [
  ('Tildelingskontoret er satt på kopi', 'Vi har satt Tildelingskontoret på kopi, slik at de kan svare deg hvis du har flere spørsmål om dette.'),
  ('Planlegge boligen selv', 'De fleste ønsker å bo hjemme så lenge som mulig, og kommunen legger opp til at flest mulig skal kunne bo i egen bolig, med hjelp hjemme ved behov. Omsorgsboliger og sykehjemsplasser går til dem som har størst behov for hjelp. Det kan derfor være lurt å vurdere om boligen du bor i, kan tilpasses. Leier du, må ombygging avtales med utleier.\n\nPasser ikke boligen lenger, kan det være bedre å flytte til en mer lettstelt og tilgjengelig bolig mens du har krefter til det og kan velge selv. Eier du boligen, kan du selge og kjøpe en som passer bedre. Leier du, kan du se etter en annen leiebolig.'),
  ('Hjelp til å tenke gjennom boligen', 'Her kan du få hjelp til å tenke gjennom dette:\n- Ergoterapeutene i kommunen gir råd om å tilpasse boligen, om du bør bli boende eller flytte, og om hva du bør tenke på ved boligbytte. Ring 67 49 63 45 for å høre når de har neste veiledning. Se [Bo trygt hjemme lengre](https://www.lorenskog.kommune.no/tjenester/helse-omsorg-og-sosiale-tjenester/fysio-og-ergoterapi/teknologi-og-hjelpemidler/bo-trygt-hjemme-lenger-2/).\n- [Hjelpemiddeltjenesten har drop-in](https://www.lorenskog.kommune.no/tjenester/helse-omsorg-og-sosiale-tjenester/fysio-og-ergoterapi/drop-intilbud-fysio-og-ergoterapi/) hver onsdag kl. 13.00–15.00 i Mailandveien 26, uten timebestilling.\n- Husbanken har [tilskudd til å gjøre boligen mer aldersvennlig](https://www.husbanken.no/person/tilskudd-til-oppgradering-av-bolig/) for deg som er over 62 år. Det gjelder både eid og leid bolig, men leier du, må utleier samtykke. Søknadsfristen er om høsten.\n- Kommunens sider for seniorer har [råd om bolig og trygghet hjemme](https://www.lorenskog.kommune.no/senior/hvordan-vil-du-bo/en-bolig-for-fremtiden/).'),
 ],
 'pass': 'Omsorgsbolig og sykehjem er Tildelingskontorets ansvar. Svar generelt når e-posten er sendt til oss, og sett tildelingskontor@lorenskog.kommune.no på kopi. Oppgi ingen ventetid, og si ikke noe om hvor syk man må være. Gå ikke inn i kritikk av kommunens tilbud til eldre. Sjekk i Famac om personen leier kommunal bolig; da er hen vår leietaker, og bytte av kommunal bolig er aktuelt i stedet for avsnittet om å leie. Brosjyren «Bo trygt hjemme» på nettet har datoer fra 2025; lenk ikke til den før den er oppdatert. Sjekk at drop-in-tiden fortsatt stemmer, og at den ikke er stengt i ferier.',
 'kilde': 'Tildelingskontorets side; [Forskrift om rett til langtidsopphold i sykehjem, Lørenskog](https://lovdata.no/dokument/LF/forskrift/2017-06-21-2550); seniorsidene «En bolig for fremtiden»; «Bo trygt hjemme lengre»; Husbanken.'},
{'id': 'sl-generelt', 'g': 'sl', 'tittel': 'Kan jeg få startlån? Hvordan søke', 'sok': 'startlån søke målgruppe egenkapital husbanken veien videre neste steg veiviser eie kjøpe bolig kjøpe leilighet eie eller leie banken sa nei banklån egen bolig leie til eie budsjett gjeld førstegangsetablerer førstegangskjøper førstegangssøker finner ikke kommune listen ordinært ufør uføretrygd uføretrygdet tilskudd botid annen kommune oslo møte samtale tolk tegnspråktolk etableringstilskudd tilskudd til etablering nedbetalingstid løpetid 50 år 40 år lang nedbetaling',
 'tekst': [
  'Startlån kan hjelpe deg som har langvarige problemer med å få lån i vanlig bank til å kjøpe egen bolig. Lånet kommer fra Husbanken, men det er kommunen som behandler søknaden.',
  'Vi ser på om du er i målgruppen, om du har spart det du har hatt mulighet til, og om du kan betjene lånet over tid og fortsatt ha nok å leve av. Hver søknad vurderes individuelt, og vi kan ikke gi en forhåndsvurdering på e-post.',
  'Før du søker, bør du lese [hva vi vurderer når du søker startlån](%s) og [om budsjett og buffer](%s). Da vet du hva søknaden må vise.\n\nNår du er klar, søker du digitalt hos Husbanken og velger kommunen du vil søke i: [Søk startlån (Husbanken)](%s).' % (L['sl_vurdering'], L['budsjett_buffer'], L['hb_sl']),
 ],
 'valg': SL_VILKAR + [
  ('Tilskudd', 'Du søker ikke om tilskudd for seg. Har du varig lav inntekt, vurderer vi i den samme søknaden om tilskudd kan gjøre det mulig for deg å betjene lån til en nøktern og egnet bolig i dagens marked.'),
  ('Finner ikke Lørenskog i søknaden', 'Husbanken har to ordninger: ordinært startlån og startlån til førstegangsetablerere. Lørenskog kommune er ikke med i ordningen for førstegangsetablerere, og derfor står ikke Lørenskog i listen over kommuner der. Du kan søke ordinært startlån hos oss. Velg «ordinært startlån» når du søker.'),
 ],
 'pass': 'Ikke vurder økonomien eller utfallet på e-post, og ikke skriv «må ha fast jobb» eller at noen «må» søke i en annen kommune. Er det tydelig at et vilkår ikke er oppfylt, bruk underpunktene («kan se ut som»). Kravet er at inntekten er fast og varig (også trygd kan være det). Lenk til kommunens side og Husbanken i stedet for å forklare regelverket. Mer om vilkårene: BOL 2.5.1.',
 'kilde': 'Kommunens nettside «Startlån»; BOL 2.5.1; retningslinjer for startlån punkt 1.1, 2.3 og 2.4; BOL 3.1.1.'},

{'id': 'sl-utenfor', 'g': 'sl', 'tittel': 'Bor i en annen kommune, vil kjøpe i Lørenskog', 'sok': 'bor i annen kommune bor utenfor flytte til lørenskog kjøpe i lørenskog botid folkeregistrert registrert tilknytning nabokommune oslo rælingen lillestrøm nittedal enebakk moss',
 'tekst': [
  'Lørenskog kommune gir som hovedregel startlån til deg som er bosatt i Lørenskog og har bodd her i minst ett år. Det kan gjøres unntak når du har sterk tilknytning til kommunen, for eksempel fordi du har bodd her tidligere, har nettverk her som du er avhengig av, eller har fast arbeid her. Om det skal gjøres unntak, vurderer vi når vi behandler søknaden.',
  'Vi anbefaler at du tar kontakt med kommunen der du bor, og spør hva som gjelder der. Mange kommuner gir bare startlån til bolig i egen kommune.',
  'Det du kan lese på våre sider om [hva vi vurderer når du søker startlån](%s) og [om budsjett og buffer](%s), kan likevel være nyttig uansett hvilken kommune du søker i.' % (L['sl_vurdering'], L['budsjett_buffer']),
 ],
 'valg': [
  ('Har tilknytning til Lørenskog', 'Mener du at du har sterk tilknytning til Lørenskog, kan du søke hos oss og forklare tilknytningen i søknaden. Legg ved dokumentasjon, for eksempel arbeidsavtale. Du søker digitalt hos Husbanken og velger Lørenskog kommune: [Søk startlån (Husbanken)](%s).' % L['hb_sl']),
  ('Haster å få en trygg bosituasjon', 'Det kan også gjøres unntak fra kravet om botid når det haster å få en trygg og stabil bosituasjon. Det vurderer vi når vi behandler søknaden.'),
  ('Flytter til Lørenskog først', 'Flytter du til Lørenskog, kan du søke startlån når du har bodd her i ett år.'),
 ] + [v for v in SL_VILKAR if v[0] in ('Mottar uføretrygd', 'Lengre nedbetalingstid')] + [
  ('Tilskudd', 'Du søker ikke om tilskudd for seg. Har du varig lav inntekt, vurderer vi i den samme søknaden om tilskudd kan gjøre det mulig for deg å betjene lån til en nøktern og egnet bolig i dagens marked.'),
 ],
 'pass': 'Bruk denne modulen i stedet for «Kan jeg få startlån?» når avsender bor utenfor Lørenskog. Ikke si noe på forhånd om hvorvidt unntak fra botidskravet vil bli gitt. Det vurderes i søknaden. Ikke skriv at noen «må» søke i en annen kommune.',
 'kilde': 'Retningslinjer for startlån punkt 2.2 og 2.3; kommunens nettside «Hva vurderer vi når du søker startlån?».'},

{'id': 'sl-forklare', 'g': 'sl', 'tittel': 'Vil forklare situasjonen før de søker', 'sok': 'forklare situasjon forhåndsvurdering før søknad vurdere meg aktuell sjanse veien videre veiviser hva vurderer dere vilkår krav kriterier ufør uføretrygd møte samtale tolk dokumentasjon bilde pdf nedbetalingstid løpetid 50 år etableringstilskudd',
 'tekst': [
  'Takk for at du forteller om situasjonen din. Vi kan ikke vurdere på forhånd om du kan få startlån. Vurderingen gjøres når vi har mottatt søknaden og dokumentasjonen.',
  'For å få startlån må du ha langvarige problemer med å få lån i vanlig bank, og du må ha spart det du har hatt mulighet til. Du må også kunne betjene lånet over tid og fortsatt ha nok å leve av.',
  'På kommunens nettside kan du lese [hva vi vurderer når du søker startlån](%s), og sette opp et budsjett i [budsjettverktøyet](%s). Mener du at du fyller vilkårene, kan du søke digitalt hos Husbanken: [Søk startlån (Husbanken)](%s). Der kan du også beskrive situasjonen din og legge ved dokumentasjon.' % (L['sl_vurdering'], L['forbruksbudsjett'], L['hb_sl']),
 ],
 'valg': SL_VILKAR + [
  ('Dokumentasjon som trengs', 'Vanligvis trenger vi siste skattemelding, de tre siste lønnsslippene eller dokumentasjon på ytelser fra Nav, oversikt over gjeld og egenkapital og dokumentasjon på botid. Alle voksne som skal bo i boligen, må være med i søknaden. Du kan laste opp PDF-filer eller ta bilder av dokumentene med telefonen.'),
  ('Har sendt dokumenter på e-post', 'Send ikke dokumentasjon på e-post. Legg den ved søknaden hos Husbanken, så blir den lagret i saken din.'),
 ],
 'pass': 'Gi generell veiledning om vilkårene, ikke en vurdering. Er det tydelig ut fra e-posten at et vilkår ikke er oppfylt, kryss av for det underpunktet: det skriver «kan se ut som», ikke at personen ikke fyller vilkårene. Lenken til søknaden skal alltid være med. Ikke skriv at noen «må» søke i en annen kommune. Gå ikke dypere inn i økonomien; det gjøres i saksbehandlingen.',
 'kilde': 'Tekstbank startlån 1.3, 1.4, 1.5, 6.2, 6.3 og 6.5; BOL 2.5.1; retningslinjer for startlån punkt 2.3, 2.4 og 2.6.'},

{'id': 'sl-bytte', 'g': 'sl', 'tittel': 'Eier bolig og trenger større eller annen bolig', 'sok': 'bytte bolig større bolig eier bolig har startlån fra før banklån boliglån selge kjøpe trangbodd flere barn husbanklån',
 'tekst': [
  'Takk for at du forteller om situasjonen. Det er ingen regel om at man ikke kan få startlån fordi man har hatt startlån før, eller fordi man eier bolig i dag. Startlån kan også gis når boligen ikke lenger passer for husstanden, for eksempel når familien har blitt større.',
  'Vilkårene er de samme som første gang: du må ha langvarige problemer med å få lån i vanlig bank, ha brukt mulighetene du har til å spare, og kunne betjene lånet over tid og fortsatt ha nok å leve av. Vi kan ikke vurdere dette på forhånd på e-post.',
  'Ved bytte av bolig må boligen du eier i dag, være solgt først. Når salget er gjennomført og dagens lån er innfridd, vet du hvor mye egenkapital du har. Det er først da vi kan vurdere om du har behov for startlån, og hvor mye. Startlånet beregnes ut fra hva som er en nøktern og egnet bolig for husstanden.',
  'Når boligen er solgt, søker du digitalt hos Husbanken: [Søk startlån (Husbanken)](%s). Legg ved oppgjøret fra salget, slik at vi ser hvor mye egenkapital du har. Les gjerne mer på kommunens side om [startlån](%s).' % (L['hb_sl'], L['startlan_k']),
 ],
 'valg': [
  ('Kontakt banken først', 'Med egenkapitalen fra salget kan det hende du får lån i vanlig bank. Vi anbefaler at du tar kontakt med banken først. Får du avslag eller et lån som ikke er stort nok til en nøktern og egnet bolig, legger du ved svaret fra banken når du søker startlån.'),
  ('Må leie i en overgangsperiode', 'Vi forstår at det kan bety at du må leie en periode mellom salg og kjøp, og at det er krevende. Ingen vet på forhånd hvor lang tid et salg tar eller hva boligen blir solgt for, og markedet varierer. Derfor gis startlån som utgangspunkt ikke til mellomfinansiering, og derfor må salget være gjennomført før vi kan behandle en søknad.'),
  ('Ber om skriftlig begrunnelse', 'Sender du en søknad, får du et skriftlig vedtak med begrunnelse og informasjon om klageadgang.'),
 ],
 'pass': 'Praksis hos oss: boligen må være solgt og salgssum og egenkapital avklart før de søker. Ikke vurder økonomien eller om de får lån, og ikke gå inn på unntak fra vilkårene. Trangboddhet er et relevant behov, men det er ikke krav om eget rom til hvert barn (BOL 2.5.1, Vurdering av boligen). Lånet gjelder en nøktern og egnet bolig, ikke ønsket størrelse (tekstbank startlån 8.2). Gi saken til saksbehandler for startlån hvis de har konkrete spørsmål om dagens lån (Intrum).',
 'kilde': 'Husbanken: ordinært startlån, boligen trenger ikke å være den første; BOL 2.5.1; tekstbank startlån 6.2 og 8.2; praksis i Lørenskog (salg før søknad), avklart 7.12.2026.'},

{'id': 'sl-tilpasning', 'g': 'sl', 'tittel': 'Tilpasse eller oppgradere bolig: lån og tilskudd', 'sok': 'tilpasning tilpasse oppgradere oppgradering aldersvennlig eldre 62 tilskudd ergoterapeut rullestol bad trinnfri ombygging bygge tilpasset hus barn med behov universell utforming energi',
 'tekst': [
  'Takk for henvendelsen. Det finnes flere ordninger for å tilpasse eller oppgradere en bolig, og hvilken som passer, kommer an på situasjonen din.',
 ],
 'valg': [
  ('Aldersvennlig oppgradering (62 år eller eldre)', 'Er minst én i husstanden 62 år eller eldre, kan du søke Husbanken om [tilskudd til aldersvennlig oppgradering av egen bolig](%s). Tilskuddet dekker inntil 25 prosent av kostnadene, og høyst 75 000 kroner. Oppgraderingen må koste minst 40 000 kroner. Du må betale arbeidet selv først, og tilskuddet blir utbetalt når arbeidet er ferdig og betalt. Arbeidet kan ikke starte før du har fått tilsagn. Søknadsfrister og vilkår står på siden til Husbanken.' % L['hb_aldersvennlig']),
  ('Lån direkte fra Husbanken', 'Du kan også søke [lån fra Husbanken](%s) til å oppgradere boligen, for eksempel for å gjøre den mer tilgjengelig eller mer energieffektiv. Det søker du direkte hos Husbanken, ikke hos oss. Ta kontakt med Husbanken før du bestiller noe, slik at du vet om du kan få lån og hvilke krav som gjelder.' % L['hb_lan']),
  ('Startlån eller tilskudd til tilpasning fra kommunen', 'Startlån og tilskudd til tilpasning fra kommunen er behovsprøvd. Vi vurderer om du er i målgruppen og har langvarige problemer med å skaffe eller beholde en egnet bolig, og om boligen er nøktern og egnet for husstanden etter tilpasningen. Les gjerne mer på kommunens side om [startlån](%s).' % L['startlan_k']),
  ('Vil bygge eller kjøpe tilpasset bolig', 'Skal dere bygge eller kjøpe en bolig som er tilpasset et familiemedlem med særlige behov, kan både lån fra Husbanken og startlån og tilskudd fra kommunen være aktuelt. Ta gjerne kontakt tidlig i planleggingen, før dere binder dere til noe, så vi kan se på hvilke ordninger som kan passe.'),
 ],
 'pass': 'Gi ingen forhåndsvurdering. Er det uklart, spør hvem som skal bo i boligen (alder), om de eier eller leier, og hva som skal gjøres. Kommer henvendelsen fra ergoterapeut, svar ergoterapeuten med de samme opplysningene og la dem orientere brukeren; skriv ikke om helseopplysninger i svaret. Konkrete spørsmål om startlån eller tilskudd til tilpasning fra kommunen sendes videre til kollegaene som jobber med startlån. Tilskuddet til aldersvennlig oppgradering er en prøveordning; sjekk beløp og frister på [Husbankens side om tilskuddet](https://www.husbanken.no/person/tilskudd-til-oppgradering-av-bolig/) før du svarer. Lån til oppgradering: [Lån fra Husbanken](https://www.husbanken.no/person/lan-fra-husbanken/).',
 'kilde': 'Husbanken: Tilskudd til aldersvennlig oppgradering av egen bolig (oppdatert 08.12.2026) og Lån fra Husbanken; innspill fra boligkonsulent 9.12.2026.'},

{'id': 'sl-status', 'g': 'sl', 'tittel': 'Har søkt: status og spørsmål om saken', 'sok': 'status behandlingstid søknad startskudd dokumentasjon saksbehandlingstid hvor lang tid',
 'tekst': [
  'Du kan følge saken din, se meldinger og sende dokumentasjon når du [logger inn hos Husbanken](%s). Der kan du også sende meldinger direkte til saksbehandler.' % L['hb_logginn'],
 ],
 'valg': [
  ('Saken er under behandling', 'Søknaden din er under behandling. Vi tar kontakt hvis vi trenger flere opplysninger.'),
  ('Venter på dokumentasjon', 'Vi venter på dokumentasjon fra deg: [hva som mangler]. Send det som melding i saken din hos Husbanken.'),
 ],
 'pass': 'Finn saken i Startskudd før du svarer. Opplysninger gis bare til søker selv. Behandlingstiden står i dialogfeltet; ikke lov noe utover det. Spørsmål som krever faglig vurdering, gis til saksbehandler. Se BOL 3.1.1, avsnittet «Når noen ringer om startlån».',
 'kilde': 'BOL 3.1.1; opplæringen «Startskudd: slik finner du fram».'},

{'id': 'sl-avslag', 'g': 'sl', 'tittel': 'Avslag: klage eller søke på nytt', 'sok': 'avslag klage søke på nytt nei startlån igjen ny søknad gjeld betalingsanmerkning',
 'tekst': [
  {'t': 'Begrunnelsen for avslaget står i vedtaket. Du kan klage innen tre uker fra du fikk vedtaket. Klagen må være skriftlig, og du bør skrive hvorfor du mener vedtaket er feil. Du kan laste opp klagen som vedlegg i søknaden din. [Logg inn hos Husbanken](%s) og finn søknaden din der. Mens en klage er til behandling, kan du ikke sende ny søknad.' % L['hb_logginn'], 'utenom_valg': 'sl-avslag:1'},
 ],
 'valg': [
  ('Søke på nytt', 'Du kan søke på nytt hvis situasjonen din endrer seg, for eksempel hvis inntekten øker varig eller gjelden går vesentlig ned. På kommunens nettside kan du lese [hva vi vurderer når du søker startlån](%s) og [om gjeld](%s).' % (L['sl_vurdering'], L['gjeld_k'])),
  ('Klagen er mottatt', 'Vi har mottatt klagen din, og den blir registrert på søknaden din. Vi har gitt beskjed til saksbehandleren din, som behandler klagen og tar kontakt med deg hvis det trengs flere opplysninger. Hvis vedtaket blir stående, sendes klagen videre til kommunens klagenemnd, og du får beskjed om det.'),
 ],
 'pass': 'Spør de hvordan de klager: grunnteksten forteller at klagen kan lastes opp som vedlegg i søknaden hos Husbanken. Kommer klagen på e-post: kryss av for «Klagen er mottatt» (da faller forklaringen om hvordan man klager bort), registrer klagen i Startskudd og gi beskjed til saksbehandler. Se BOL 2.5.4.',
 'kilde': 'BOL 2.5.4; BOL 3.1.1.'},

{'id': 'sl-har-lan', 'g': 'sl', 'tittel': 'Har startlån: avdragsfrihet, rente, bytte bolig', 'sok': 'avdragsfrihet avdrag termin betale rente intrum innfri bytte bolig pant',
 'tekst': [
  'Takk for henvendelsen. Vi har sendt den videre til kollegaene våre som jobber med startlån, og de svarer deg så snart de kan.',
 ],
 'valg': [
  ('Søker avdragsfrihet', 'Søknaden blir vurdert ut fra hele økonomien din. Har du ikke sendt det allerede, er det fint om du har dette klart når kollegaen vår tar kontakt med deg:\n\n- hvorfor du trenger avdragsfrihet, og hvor lenge\n- oversikt over inntekten din, for eksempel lønn, pensjon eller utbetalinger fra Nav\n- oversikt over faste utgifter hver måned, for eksempel felleskostnader, strøm, forsikring og andre lån\n- siste skattemelding\n\nOversikt over inntekten din finner du på skatteetaten.no under «Meg selv» og «Inntekter og arbeidsforhold». Kollegaen vår sier fra hvordan du kan sende det.'),
 ],
 'pass': 'Svar ikke på selve spørsmålet om avdragsfrihet, rente, pant eller innfrielse. Send e-posten videre til kollegaene som jobber med startlån; de behandler dette (BOL 2.5.2 og 2.5.3). Kryss av for «Søker avdragsfrihet» når søknaden mangler begrunnelse eller opplysninger om inntekt og utgifter. Søkeren blir bedt om å ha opplysningene klare, ikke om å sende dem til fellespostkassen. Kommer det likevel dokumenter hit, send dem videre til samme kollega som fikk den første e-posten. Henvendelsen må komme fra låntaker selv eller noen med fullmakt.',
 'kilde': 'BOL 2.5.2; BOL 2.5.3.'},

# ---------------- BOSTØTTE ----------------
{'id': 'bs-soke', 'g': 'bs', 'tittel': 'Kan jeg få bostøtte? Hvordan søke', 'sok': 'bostøtte søke kalkulator frist husbanken støtte til husleie lav inntekt',
 'tekst': [
  'Bostøtte er en statlig støtte for deg som har lav inntekt og høye boutgifter. Husbanken har ansvaret for ordningen. Hvor mye du kan få, avhenger av hvor mange som bor i husstanden, samlet inntekt og boutgifter.',
  'I [bostøttekalkulatoren](%s) kan du sjekke om du kan få bostøtte. Du søker på [husbanken.no](%s). Søknadsfristen er den 25. hver måned, og bostøtten utbetales rundt den 20. måneden etter. Se [utbetalingsdatoene](%s).' % (L['hb_kalk'], L['hb_bs'], L['hb_utbet']),
  {'t': 'Du må være registrert i Folkeregisteret som bosatt på adressen du søker for. Har du nylig flyttet, må du først melde flytting på [skatteetaten.no](%s).' % L['flytte'], 'utenom_valg': 'bs-soke:2'},
 ],
 'valg': [
  ('Har ikke BankID', 'Har du ikke BankID, kan du søke på papir. Skriv ut [søknadsskjemaet fra Husbanken](%s), fyll det ut og send det med dokumentasjon til Lørenskog kommune v/Boligkontoret, postboks 304, 1471 Lørenskog. Søknaden må være hos oss innen den 25. i måneden. Andre skjemaer finner du på [Husbankens side om skjemaer](%s).' % (L['hb_skjema9s01'], L['hb_skjemaer'])),
  ('Informasjon på andre språk', 'Husbanken har [informasjon om bostøtte på flere språk](%s).' % L['hb_sprak']),
  ('Flytter', 'Når du flytter, må du søke bostøtte på nytt. Før du kan søke for den nye boligen, må adressen være registrert i Folkeregisteret. Når du søker bostøtte, kommer adressen du er registrert på, opp automatisk. Meld derfor flytting på [skatteetaten.no](%s) så snart du vet innflyttingsdatoen, og oppgi den datoen i flyttemeldingen. Du kan melde flytting tidligst 31 dager før du flytter. Det tar ofte et par uker før den nye adressen er registrert.' % L['flytte']),
  ('Høy husleie', 'Det er en øvre grense for hvor høye boutgifter som tas med når bostøtten beregnes. Er husleien høyere enn grensen, regnes bostøtten ut fra grensen. Bostøttekalkulatoren tar hensyn til dette.'),
 ],
 'pass': 'Alle på Boligkontoret kan veilede om bostøtte. Vi viser til selvhjulpenhet: tilby hjelp til utfylling bare når personen ikke klarer det selv, for eksempel på grunn av språk eller funksjonsnedsettelse, og vurder tolk. Ikke regn ut eller lov beløp. Regelverk og satser endres, så sjekk Husbankens veileder før du svarer på spørsmål om beregning og inntektsgrenser. Se BOL 2.5.5. Øvre grense for boutgifter i Lørenskog fra ' + _g.GJELDER_FRA + ': ' + _g.kort() + '. Boutgifter over grensen regnes ikke med. Det er ikke det samme som Navs husleietak. Se [Grenseverdier i bostøttesystemet](' + _g.SYSTEM + ') og [forskrift om bostøtte § 3](' + _g.LOV + ').',
 'kilde': 'BOL 2.5.5; husbanken.no/person/bostotte; kommunens side «Bostøtte og økonomisk hjelp».'},

{'id': 'bs-status', 'g': 'bs', 'tittel': 'Status, vedtak og utbetaling', 'sok': 'bostøtte status vedtak utbetaling ikke fått penger forsinket',
 'tekst': [
  'Du finner vedtak, brev og meldinger om bostøtten når du [logger inn i Min bostøtte hos Husbanken](%s). Bostøtten utbetales rundt den 20. hver måned. Se [utbetalingsdatoene](%s).' % (L['hb_logginn'], L['hb_utbet']),
 ],
 'valg': [
  ('Søknaden manglet opplysninger', 'Søknaden din manglet [hva]. Sender du det innen én måned etter fristen, kan saken behandles uten at du må klage.'),
  ('Har sjekket saken (papirsøkere)', 'Vi har sjekket saken din. [Status].'),
 ],
 'pass': 'Bare boligkonsulenter med tilgang slår opp i bostøttesystemet, og bare i en konkret sak. Opplysninger gis bare til søker eller noen med fullmakt. Rettet sak innen én måned: se BOL 2.5.5, «Mangler».',
 'kilde': 'BOL 2.5.5; husbanken.no (har søkt eller mottatt bostøtte).'},

{'id': 'bs-endring', 'g': 'bs', 'tittel': 'Endringer: kontonummer, inntekt, husstand, husleie', 'sok': 'bostøtte endring kontonummer inntekt flytte husleie korrigering',
 'tekst': [
  'Du må melde fra til Husbanken når noe endrer seg som kan påvirke bostøtten, for eksempel nytt kontonummer, at noen flytter inn eller ut, nye boutgifter eller endret inntekt. Se [meld fra om endringer (Husbanken)](%s).' % L['hb_endring'],
 ],
 'valg': [
  ('Kan ikke logge inn', 'Kan du ikke logge inn, kan du sende endringen skriftlig til oss, så hjelper vi deg.'),
 ],
 'pass': 'Endringer meldt til kommunen registreres i bostøttesystemet av saksbehandler. Kontroller at den som melder, er søker eller har fullmakt.',
 'kilde': 'Forskrift om bostøtte § 11; BOL 2.5.5; husbanken.no.'},

{'id': 'bs-klage', 'g': 'bs', 'tittel': 'Klage på vedtak om bostøtte', 'sok': 'bostøtte klage vedtak',
 'tekst': [
  'Du kan klage innen tre uker fra du fikk vedtaket. Klagen må være skriftlig og underskrevet, og du må skrive hvilken måned (termin) klagen gjelder. Les gjerne mer på [husbanken.no om klage](%s).' % L['hb_klage'],
  'Kommunen forbereder klagen og sender den til Husbanken, som avgjør den.',
 ],
 'valg': [
  ('Klager på inntekten', 'Inntekten hentes automatisk fra Skatteetaten, ut fra det arbeidsgiver eller Nav har meldt inn. Det er måneden inntekten ble utbetalt, som teller. Du kan se hva som er meldt inn ved å logge inn på [skatteetaten.no](https://www.skatteetaten.no/) og velge «Meg selv» og «Inntekter og arbeidsforhold». Er inntekten feil, må du kontakte arbeidsgiveren eller Nav og få den rettet. Blir den rettet, beregnes bostøtten på nytt automatisk, og du trenger ikke å klage.'),
  ('Klagen er mottatt', 'Vi har mottatt klagen din. Vi ser på saken og sender den videre til Husbanken, som behandler den. Du får svar fra Husbanken.'),
 ],
 'pass': 'Vurder klagen først: er den dokumentert og reell? Gjelder den inntekten, veiled først (underpunktet «Klager på inntekten»). Kommunen avviser ikke klager som kommer for sent. Se bostøttearket og BOL 2.5.5, «Klage».',
 'kilde': 'BOL 2.5.5; bustøttelova; forvaltningsloven § 29.'},

# ---------------- LEIETAKERE ----------------
{'id': 'le-feil', 'g': 'leie', 'tittel': 'Feil eller skade i boligen', 'sok': 'melding tekstmelding befaring feil skade vedlikehold lekkasje vannlekkasje ovn varme mangel reparasjon fikse',
 'tekst': [
  'Takk for beskjed.',
 ],
 'valg': [
  ('Bestilt utbedring', 'Vi har registrert saken og bestilt utbedring. Du blir kontaktet for å avtale tid.'),
  ('Trenger mer informasjon', 'For at vi skal kunne hjelpe deg, ber vi deg sende adresse og leilighetsnummer, hva som er feil og hvor i boligen, om det haster, og når vi kan nå deg. Legg gjerne ved bilde av feilen.'),
  ('Akutt skade utenom åpningstid', 'Er det en akutt skade som ikke kan vente, for eksempel vannlekkasje, ring oss på %s. På kveld og i helger kontakter du %s. Steng stoppekranen mens du venter hvis det renner vann.' % (TLF, VAKT)),
  ('Gjelder fellesareal i borettslag eller sameie', 'Feil i fellesarealer, som oppgang, heis, vaskeri eller utearealer, meldes til styret eller vaktmesteren i borettslaget eller sameiet.'),
  ('Hvitevarer', 'Vi har ansvar for utstyr som hører til boligen og er utslitt. Hvitevarer, som komfyr og kjøleskap, og annet løsøre som ikke er med i leiekontrakten, er ditt eget. Er det ødelagt, må du selv skaffe nytt. Nav kan i noen tilfeller gi støtte.'),
  ('Tips om feilsøking', 'På kommunens side [Praktisk hjelp med kommunal bolig](%s) finner du råd om hva du kan sjekke selv, for eksempel ved tett sluk, strømbrudd eller kald bolig.' % L['praktisk']),
  ('Legger ved kjerneheftet', 'Vi legger ved et hefte med praktisk informasjon om å bo i kommunal bolig. Alle nye leietakere får nå heftet når de flytter inn, så det er ikke sikkert du har fått det tidligere. I heftet finner du blant annet hvem som har ansvar for hva, råd om inneklima og brannsikkerhet, hva du gjør ved skadedyr, og hva som gjelder når du flytter ut. Ta gjerne vare på det.'),
  ('Gjelder fellesareal i kommunalt bygg', 'Gjelder feilen oppgang, fellesrom eller utearealer i et bygg kommunen eier, gir vi beskjed videre til dem som har ansvaret for bygget.'),
 ],
 'pass': 'Den som tar imot henvendelsen, bestiller. Avklar hva som er feil, hvor i boligen og om det haster; kan leietaker ordne det selv med veiledning, oppfordre til det. Registrer bestillingen i [Famac](%s): Utleie › Leieobjekter › søk opp boligen › Aktiviteter › Ny aktivitet. Tagg «Boligkontoret» (og «brann» eller «elektro» ved behov), kategori Drift, ansvarlig alltid vedlikeholdsansvarlig, utførende Drift eller leverandør fra [avtalekatalogen](%s), skriv når leietaker kan nås. Haster det, for eksempel vannlekkasje: ring leverandøren i tillegg og sett prioritet «høy» eller «kritisk». Større arbeid drøftes med fagansvarlig. Ansvar: inne i boligen er det Boligkontoret; bygning og fellesareal i borettslag eller sameie er styret (se boligarket og [kontaktlisten](%s)); i kommunale bygg er det Eiendom, og saken meldes som avvik i Famac ([veileder](%s)). Ikke lov dato for utbedring. Skal leietaker varsles om at håndverker eller Drift kommer, kan du sende SMS eller e-post fra Famac, se [Famac: varsle leietakere på SMS eller e-post](https://x09.ksx.no/system.php?item=34563&ok=pjzhfvtb2rn0d8w). Se BOL 2.3.2.' % (_cd(34376), _cd(34507), _cd(34484), _cd(33398)) + ' Underpunktet «Legger ved kjerneheftet»: legg ved [Kjernehefte for leietakere (PDF)](%s) som vedlegg i e-posten. Lenken virker bare internt, så send aldri selve lenken.' % INT['kjernehefte'],
 'kilde': 'Kommunens side «Praktisk hjelp med kommunal bolig»; BOL 2.3.2; BOL 3.1.1.'},

{'id': 'le-praktisk', 'g': 'leie', 'tittel': 'Praktiske spørsmål: hva kan jeg sjekke selv?', 'sok': 'praktisk ringeklokke porttelefon vann stoppekran lekkasjestopper tett sluk avløp toalett røykvarsler batteri brannslukker elsykkel sparkesykkel lading søppel avfall storavfall roaf mugg fukt lufting temperatur komfyr komfyrvakt sikring kjøkkenvifte filter',
 'tekst': [
  'Takk for henvendelsen. Som leietaker har du ansvar for det daglige vedlikeholdet inne i boligen. På kommunens side [Praktisk hjelp med kommunal bolig](%s) finner du råd om hva du kan sjekke selv, og når du skal si fra til oss.' % L['praktisk'],
 ],
 'valg': [
  ('Ringeklokke', 'Hører du ikke ringeklokken, sjekk først volumet ved å trykke to ganger på snakkeknappen. Sjekk gjerne også om ringeklokken hos naboen virker. Virker den fortsatt ikke, gi oss beskjed.'),
  ('Ikke vann eller tett avløp', 'Har du ikke vann, sjekk om lekkasjestopperen har slått seg av. Er vasken eller toalettet tett, prøv først med stempel eller avløpsåpner. Hjelper ikke det, gi oss beskjed.'),
  ('Komfyr og kjøkkenvifte', 'Virker ikke komfyren, sjekk komfyrvakten og sikringene. Er komfyren ødelagt, må du selv kjøpe ny. Trekker kjøkkenviften dårlig, rengjør filteret. Virker den fortsatt ikke, gi oss beskjed.'),
  ('Røykvarsler, brannslukker og lading', 'Test røykvarsleren hver måned med testknappen, og bytt batteri én gang i året. Trenger du batteri eller ny røykvarsler, kan du få det hos oss. Klarer du ikke å bytte batteriet selv, gi oss beskjed, så bytter vi det. Sjekk at viseren på brannslukkeren står på grønt. Står den på rødt, gi oss beskjed. Elsykkel og elsparkesykkel bør ikke lades inne. Må du lade inne, bruk originalladeren, ha laderen på et underlag som ikke kan brenne, og lad bare på dagtid mens du er hjemme.'),
  ('Fukt og mugg', 'Luft ofte og hold ventilene åpne. Temperaturen bør være mellom 20 og 22 grader, og møbler bør stå minst 10 cm fra ytterveggene. Mugg på glatte flater kan vaskes bort med klor. Går det ikke bort, gi oss beskjed. Er boligen kald, eller trekker det fra vinduene, gi oss også beskjed.'),
  ('Avfall og storavfall', 'Husholdningsavfall hentes av ROAF. Storavfall må du selv levere på en gjenvinningsstasjon. Ting som blir satt i fellesarealer, blir fjernet, og du må betale for det.'),
  ('Legger ved kjerneheftet', 'Vi legger ved et hefte med praktisk informasjon om å bo i kommunal bolig. Alle nye leietakere får nå heftet når de flytter inn, så det er ikke sikkert du har fått det tidligere. I heftet finner du blant annet hvem som har ansvar for hva, råd om inneklima og brannsikkerhet, hva du gjør ved skadedyr, og hva som gjelder når du flytter ut. Ta gjerne vare på det.'),
  ('Legger ved boligarket', 'Vi legger ved boligarket for boligen din. Der finner du praktisk informasjon om stedet du bor, for eksempel avtaler borettslaget eller sameiet har om TV og internett.'),
 ],
 'pass': 'Henvisning og tips når leietaker kan løse det selv. Ved lekkasje eller andre feil som må utbedres, bruk «Feil eller skade i boligen» og registrer bestillingen i Famac (BOL 2.3.2). Underpunktet «Legger ved kjerneheftet»: legg ved [Kjernehefte for leietakere (PDF)](%s) som vedlegg i e-posten. Lenken virker bare internt, så send aldri selve lenken.' % INT['kjernehefte'],
 'kilde': 'Kommunens side «Praktisk hjelp med kommunal bolig» (oppdatert 25.09.2026); Innflyttingsmappen: Kjernehefte for leietakere (Compilo 34395).'},

{'id': 'le-skadedyr', 'g': 'leie', 'tittel': 'Skadedyr og veggedyr', 'sok': 'skadedyr veggedyr kakerlakk mus rotter insekter',
 'tekst': [
  'Takk for at du sier fra. Hvem som har ansvar for å bekjempe skadedyr, avhenger av hva slags skadedyr det er og hvor du bor. Uansett bør du ikke bruke insektmiddel selv eller sette møbler eller andre ting ut i trapp eller fellesrom. Det kan spre problemet til naboene.',
 ],
 'valg': [
  ('Veggedyr', 'Det er du som leietaker som har ansvar for å bli kvitt veggedyr. Kontakt innboforsikringen din, den dekker ofte bekjempelsen. Har du ikke innboforsikring, eller dekker den ikke skadedyr, gi oss beskjed. Da sender vi et skadedyrfirma for å undersøke boligen. Er det veggedyr, kan du bestille bekjempelse selv, eller vi bestiller den og du får faktura.'),
  ('Kakerlakker, mus eller rotter', 'I bygg som kommunen eier, er det vi som sørger for bekjempelsen. Vi bestiller skadedyrfirma og tar kontakt med deg for å avtale tid.'),
  ('Bor i borettslag eller sameie', 'Bor du i borettslag eller sameie, er det borettslaget eller sameiet som har ansvar for å bekjempe kakerlakker, mus og rotter. Meld også fra til styret eller vaktmesteren der du bor.'),
  ('Veggedyr: mer informasjon', 'Les gjerne mer om veggedyr hos [Folkehelseinstituttet](%s).' % L['fhi_veggedyr']),
  ('Legger ved kjerneheftet', 'Vi legger ved et hefte med praktisk informasjon om å bo i kommunal bolig. Alle nye leietakere får nå heftet når de flytter inn, så det er ikke sikkert du har fått det tidligere. I heftet finner du blant annet hvem som har ansvar for hva, råd om inneklima og brannsikkerhet, hva du gjør ved skadedyr, og hva som gjelder når du flytter ut. Ta gjerne vare på det.'),
 ],
 'pass': 'Spør hva slags skadedyr det er. Veggedyr er leietakers ansvar gjennom innboforsikringen; vi sender firma for å undersøke bare når de ikke har forsikring eller den ikke dekker skadedyr. Kakerlakker, mus og rotter i bygg kommunen eier: vi bestiller. I borettslag og sameie bekjemper borettslaget eller sameiet, men henvendelsen skal likevel registreres hos oss. Skyldes skadedyrene noe som er leietakers ansvar, kan leietaker måtte betale. Se BOL 2.3.4 og kjerneheftet kapittel 6 og 7. Underpunktet «Legger ved kjerneheftet»: legg ved [Kjernehefte for leietakere (PDF)](%s) som vedlegg i e-posten. Lenken virker bare internt, så send aldri selve lenken.' % INT['kjernehefte'],
 'kilde': 'Kjernehefte for leietakere kapittel 3, 6 og 7; BOL 2.3.4; kommunens side «Praktisk hjelp med kommunal bolig».'},

{'id': 'le-nokkel', 'g': 'leie', 'tittel': 'Nøkler og lås', 'sok': 'pris koster nøkkel lås mistet nøkkelbrikke systemnøkkel',
 'tekst': [
  'Mister du en nøkkel, må du betale for ny. Gi oss beskjed om hvilke nøkler du trenger, så bestiller vi dem og tar kontakt når de er klare.',
 ],
 'valg': [
  ('Veiledende priser', 'Prisene er veiledende. En vanlig nøkkel eller brikke koster fra 200 kroner, og en nummerert systemnøkkel fra 500 kroner. Går nøkkelen også til oppgang, postkasse eller fellesrom i borettslaget eller sameiet, gjelder borettslagets eller sameiets pris. Den kan være høyere.'),
  ('Egen pris', 'Den nye nøkkelen koster [beløp] kroner.'),
  ('Tips om reservenøkkel', 'Det er lurt å ha en reservenøkkel til boligen og postkassen hos familie eller en nabo du stoler på.'),
  ('Har mistet alle nøkler', 'Har du mistet alle nøklene til boligen, må låsen byttes. Det bestiller og betaler du selv hos en låsesmed. Gi oss beskjed når det er gjort, og lever ett eksemplar av den nye nøkkelen til oss.'),
  ('Lås virker ikke', 'Takk for beskjed. Vi registrerer saken og bestiller utbedring, og du blir kontaktet for å avtale tid.'),
 ],
 'pass': 'Pris er valgfritt. Kryss av for «Veiledende priser», bruk «Egen pris» når du vet hva akkurat denne nøkkelen koster, eller send svaret uten pris. Prisene følger prislisten i kjerneheftet (oktober 2026). Se BOL 2.2.3 Nøkkelhåndtering.',
 'kilde': 'Kommunens side «Praktisk hjelp med kommunal bolig»; BOL 2.2.3.'},

{'id': 'le-faktura', 'g': 'leie', 'tittel': 'Husleie og faktura', 'sok': 'faktura husleie betale min side avtalegiro efaktura kopi utsette regning betaling forfall',
 'tekst': [
  'Du får faktura for husleien hver måned. Den gjelder inneværende måned og skal betales innen den 20. Du finner fakturaene dine på [Min side](%s). Det kan være lurt å opprette avtalegiro eller eFaktura i nettbanken, så husleien blir betalt i tide.' % L['minside'],
 ],
 'valg': [
  ('Finner ikke fakturaen', 'Finner du ikke fakturaen på Min side, kan du svare på denne e-posten med kundenummeret ditt, så hjelper vi deg.'),
  ('Vil utsette eller dele betalingen', 'Det er ikke mulig å endre forfallsdato eller utsette betalingen. Har du ikke penger til husleien, ta kontakt med Nav Lørenskog så tidlig som mulig.'),
  ('Trekk i trygd', 'Du kan få husleien trukket fra trygden din. Gi oss beskjed, så sender vi deg skjema for trekk.'),
  ('Mer om husleie', 'Les gjerne mer på [kommunens side om husleie](%s).' % L['husleie']),
 ],
 'pass': 'Gjeldende husleie for boligen står i [Husleiepriser](%s) (internt). Betalingsstatus sjekkes i Xledger (BOL 3.2.2).' % INT['husleiepriser'] + ' Saker som er sendt til inkasso, vises ikke der; da sendes spørsmålet på e-post til fakturering@lorenskog.kommune.no.',
 'kilde': 'Kommunens side «Husleie»; BOL 3.1.1; BOL 3.2.2.'},

{'id': 'le-inkasso', 'g': 'leie', 'tittel': 'Inkassovarsel og purring', 'sok': 'inkasso inkassovarsel purring betalt uenig kopi faktura inkassobrev betalingsanmerkning gjeld',
 'tekst': [
  'Kommunen sender automatisk inkassovarsel når en faktura fortsatt er ubetalt 14 dager etter forfall. Det kommer ett varsel per faktura, på e-post eller i posten på samme måte som fakturaen, og varselet har purregebyr.',
 ],
 'valg': [
  ('Er uenig i kravet', 'Vi ser på saken din og kommer tilbake til deg. Skriv gjerne hva du mener er feil, og send fakturanummeret.'),
  ('Trenger kopi av fakturaen', 'Fakturaer med fakturadato fra og med 1. januar 2026 finner du på [Min side](%s). Trenger du kopi av en eldre faktura, send e-post til fakturering@lorenskog.kommune.no. Skriv «fakturakopi» i emnefeltet, og ta med fakturanummer eller kundenummer.' % L['minside']),
  ('Mener fakturaen er betalt', 'Send e-post til fakturering@lorenskog.kommune.no med «betalt» og kundenummeret ditt i emnefeltet. Skriv beløpet, datoen du betalte, kontoen du betalte fra og til, og KID eller annen referanse du brukte.'),
  ('Saken er sendt til inkasso, eller vil delbetale', 'Send e-post til fakturering@lorenskog.kommune.no og oppgi kundenummeret ditt.'),
  ('Klarer ikke å betale', 'Klarer du ikke å betale, ta kontakt med Nav Lørenskog så tidlig som mulig. Ubetalt husleie kan føre til at du mister boligen.'),
  ('Mer informasjon', 'Les gjerne mer på [kommunens side med fakturainformasjon](%s).' % L['faktinfo']),
 ],
 'pass': 'Fra 7.12.2026 sendes inkassovarsler automatisk. Er leietaker uenig i selve kravet, behandler Boligkontoret henvendelsen, fordi vi står som kontaktpunkt på husleiefakturaen. Kopi, betaling, inkasso og delbetaling går til fakturering@. Kommunens nettside om husleie beskriver fortsatt purring etter 15 til 20 dager og advarsel etter tre uker.',
 'kilde': 'BOL 3.1.1 (7.12.2026); guide «Henvendelser om inkassovarsler» fra økonomi 3.12.2026; kommunens side «Fakturainformasjon til innbyggere».'},

{'id': 'le-regulering', 'g': 'leie', 'tittel': 'Endret husleie (indeksregulering)', 'sok': 'indeksregulering gjengs leie økning husleie varsel',
 'tekst': [
  'Husleien justeres hvert år. Etter ett og to år følger den prisveksten (konsumprisindeksen). Hvert tredje år justeres den etter hvordan leieprisene ellers har endret seg i markedet (gjengs leie). Du får varsel om endringen på forhånd.',
  'Gjør endringen det vanskelig å betale husleien, kan du søke [bostøtte fra Husbanken](%s) og ta kontakt med Nav om økonomisk støtte. Les gjerne mer på [kommunens side om husleie](%s).' % (L['hb_bs'], L['husleie']),
 ],
 'valg': [
  ('Har sendt innsigelse', 'Vi har mottatt innsigelsen din og ser på saken. Du får svar fra oss.'),
 ],
 'pass': 'Gjeldende husleie for boligen står i [Husleiepriser](%s) (internt). Innsigelser mot regulering gis til den som har ansvaret for husleieregulering.' % INT['husleiepriser'] + ' Se BOL 2.3.1 og 3.3.2.',
 'kilde': 'Kommunens side «Husleie»; BOL 2.3.1; BOL 3.3.2; husleieloven kap. 4.'},

{'id': 'le-oppsigelse', 'g': 'leie', 'tittel': 'Oppsigelse og utflytting', 'sok': 'si opp oppsigelse flytte ut utflytting nøkler vask veien videre kjøpt bolig flytter',
 'tekst': [
  'Vi har mottatt oppsigelsen din. Oppsigelsestiden er tre måneder, og måneden du sier opp i, regnes med. Leieforholdet ditt avsluttes [dato]. Du betaler husleie i hele oppsigelsestiden, også hvis du flytter tidligere.',
  'Ta kontakt med oss for å avtale utflytting. Da leverer du nøklene, vasken blir godkjent, og vi går gjennom boligen sammen. Boligen skal være ren, ryddig og tømt, også boden. Les gjerne mer på [kommunens side om leiekontrakt](%s).' % L['kontrakt'],
 ],
 'valg': [
  ('Vil flytte før oppsigelsestiden er ute', 'Ønsker du å avslutte leieforholdet før oppsigelsestiden er ute, vurderer vi om det er mulig. Vi gir deg svar.'),
  ('Oppsigelsen er ikke skriftlig fra leietaker', 'Oppsigelsen må komme skriftlig fra leietaker selv, eller fra noen med fullmakt.'),
  ('Legger ved kjerneheftet', 'Vi legger ved et hefte med praktisk informasjon om å bo i kommunal bolig. Alle nye leietakere får nå heftet når de flytter inn, så det er ikke sikkert du har fått det tidligere. I heftet finner du blant annet hvem som har ansvar for hva, råd om inneklima og brannsikkerhet, hva du gjør ved skadedyr, og hva som gjelder når du flytter ut. Ta gjerne vare på det.'),
 ],
 'pass': 'Regn ut sluttdato: oppsigelse 10. mars gir slutt 31. mai. Tidligere avslutning avklares med fagansvarlig før du svarer ja; skriv ikke «vi er ikke så strenge». Se BOL 2.2.2. Underpunktet «Legger ved kjerneheftet»: legg ved [Kjernehefte for leietakere (PDF)](%s) som vedlegg i e-posten. Lenken virker bare internt, så send aldri selve lenken.' % INT['kjernehefte'],
 'kilde': 'Kommunens side «Leiekontrakt»; BOL 2.2.2; BOL 3.1.1.'},

{'id': 'le-nabo', 'g': 'leie', 'tittel': 'Klage på nabo, støy og bomiljø', 'sok': 'nabo støy bråk klage bomiljø trusler rus politi styret borettslag anonym',
 'tekst': [
  {'t': 'Takk for at du sier fra. For at vi skal kunne følge opp klagen, trenger vi en skriftlig beskrivelse av:', 'utenom_valg': ['le-nabo:1', 'le-nabo:8']},
  {'t': '- hva som har skjedd\n- når og hvor det skjedde (dato og klokkeslett, eller hvor lenge det har pågått)\n- hvem klagen gjelder, hvis du vet det (adresse eller leilighetsnummer)\n- hvordan det påvirker deg\n- om du har tatt det opp med den det gjelder', 'utenom_valg': ['le-nabo:1', 'le-nabo:8']},
 ],
 'valg': [
  ('Akutt bråk', 'Er det akutt bråk, kan du ringe oss på %s. Utenom åpningstiden kan du kontakte %s. Opplever du at du eller andre er i fare, ring politiet på 112. Gjelder det uro eller kriminalitet som ikke haster, kan du melde fra til politiet på 02800.' % (TLF, VAKT)),
  ('Klagen er mottatt', 'Vi har mottatt klagen og vil følge opp saken. Vi har taushetsplikt og kan derfor ikke gi opplysninger om andre leietakere eller om hvordan saken følges opp med dem.'),
  ('Bor i borettslag eller sameie', 'Bor du i et borettslag eller sameie, bør du også melde fra til styret. Styret kan sende en samlet klage på vegne av flere beboere. Beskriv da hva som har skjedd, når og hvor.'),
  ('Flere naboer har opplevd det samme', 'Har flere naboer opplevd det samme, bør hver av dere sende inn en egen klage, med dato, klokkeslett og hva som skjedde. Hver klage blir registrert, og flere klager gir et bedre grunnlag for å følge opp.'),
  ('Vi tar det på alvor', 'Vi tar henvendelsen din på alvor.', 'foran'),
  ('Vi kontakter beboeren', 'Vi tar kontakt med beboeren det gjelder for å høre vedkommendes beskrivelse av situasjonen.'),
  ('Meld fra om nye hendelser', 'Skjer det flere ganger, kan du fortsatt melde fra om hver hendelse, gjerne med dato, tidspunkt og en kort beskrivelse av hva som skjedde. Gjentatte og dokumenterte brudd på husordensreglene kan føre til at vi sender et formelt varsel til den det gjelder.'),
  ('Ønsker å bytte bolig', 'Ønsker du å bytte bolig, kan du søke om det med vanlig [søknad om kommunal bolig i KOBO](https://kommunalbolig.husbanken.no/?behandlingsansvarlig=842566142). Kryss av for bytte og skriv hvorfor du søker. Vi kan ikke love at det finnes en annen bolig som passer, og det er ikke vi som avgjør om bytte blir innvilget.'),
  ('Klagen kommer fra styret', 'Det er fint at dere tar kontakt tidlig, slik at vi kan forebygge konflikter. Vi tar kontakt med leietakeren vår, men trenger først litt mer informasjon:\n\n- Er det én eller flere beboere som har klaget?\n- Er det bekreftet at det kommer fra vår bolig, for eksempel etter befaring i oppgangen?\n- Når har det skjedd (datoer og klokkeslett)?\n- Har dere en logg eller skriftlig klage, og et telefonnummer vi kan nå dere på?\n\nVi gir dere beskjed om at saken følges opp. Av hensyn til taushetsplikten kan vi ikke gi opplysninger om leietakeren.'),
  ('Uklart om det gjelder kommunal bolig', 'Vet du om det gjelder en bolig kommunen leier ut? Vi kan bare følge opp forhold i kommunale boliger. Gjelder det en annen bolig, bør du ta det opp med styret i borettslaget eller sameiet, eller med utleieren.'),
  ('Hva vi kan gjøre som utleier', 'Som utleier kan vi sende leietakeren en skriftlig klage når det er brudd på leiekontrakten eller husordensreglene, med en klar oppfordring om å endre atferd. Vi kan ikke komme uanmeldt inn i boligen. Blir det ikke bedre, kan vi avtale en befaring.'),
  ('Bruk fellespostkassen', 'Send gjerne nye henvendelser til fellespostkassen vår, boligkontoret@lorenskog.kommune.no, og ikke til en enkelt ansatt. Da blir saken fulgt opp også ved ferie og fravær.'),
 ],
 'pass': 'Henvendelser fra politiet om nøkler, opplysninger eller bruk av bolig følger BOL 1.2.3. Ta klagen på alvor, men anta ingenting på vegne av klager eller styret, og konkluder ikke med at forholdene skyldes vår leietaker. Det er vår oppgave å få dokumentert de faktiske forholdene. Foreligger det bare opplysninger fra én part, hører vi den andre parten før noe konkluderes. Er det klage på en ny beboer i borettslag, be gjerne om at det bekreftes via styret. Styret får bare vite at saken følges opp (BOL 2.3.7). Vi gir ikke opplysninger om leietakeren, verken til styret eller til den som klager; styret har ikke taushetsplikt om andres personlige forhold slik vi har. Muntlige klager noteres med dato (BOL 2.3.7), men en formell advarsel til leietaker må bygge på skriftlige klager. Be derfor om en skriftlig beskrivelse, også når klagen kommer muntlig eller den som klager vil være anonym. Er det en observasjon fra én kilde, ring gjerne den som klager før du kontakter leietaker, og sjekk at det er riktig leietaker og riktig kilde (lukt og lyd kan komme fra andre enheter eller fra uteområdet). Leietakeren skal også bli hørt; en uberettiget klage kan gjøre at hen føler seg lite velkommen. Registrer henvendelsen i Websak og KOBO. Gjentatte klager noteres i KOBO og tas med i vurderingen når leiekontrakten skal fornyes. Se BOL 2.3.7 Klager på bomiljø. Gjelder det bekymring for en beboer, se BOL 2.3.5.',
 'kilde': 'Kommunens side «Klager og tilbakemeldinger»; BOL 2.3.7; BOL 1.2.3; BOL 3.1.1.'},

{'id': 'le-husdyr', 'g': 'leie', 'tittel': 'Husdyr', 'sok': 'husdyr hund katt dyr',
 'tekst': [
  'Du må ha skriftlig tillatelse fra oss før du tar inn dyr i boligen. Fyll ut [søknad om å ha husdyr](%s) og send den til boligkontoret@lorenskog.kommune.no. Du får skriftlig svar.' % L['husdyr'],
 ],
 'valg': [],
 'pass': 'Søknaden har en erklæring om dyrehold som blir en del av leiekontrakten. Lagres på leietakers sak i KOBO.',
 'kilde': 'Husordensreglene; BOL 3.1.1.'},

{'id': 'le-endre', 'g': 'leie', 'tittel': 'Pusse opp, male og endringer', 'sok': 'pusse opp male maling endringer vaskemaskin',
 'tekst': [
  'Ønsker du å pusse opp eller gjøre endringer i boligen, må du avtale det med oss før du begynner. Du betaler selv, og det skal brukes lyse, nøytrale farger. Installasjon av vaskemaskin eller oppvaskmaskin krever også samtykke fra oss.',
 ],
 'valg': [],
 'pass': 'Spør hva leietakeren vil gjøre, og avklar med vedlikeholdsansvarlig før du svarer ja.',
 'kilde': 'Kommunens side «Praktisk hjelp med kommunal bolig»; husordensreglene; BOL 3.1.1.'},

{'id': 'le-tv', 'g': 'leie', 'tittel': 'TV, internett og parkering', 'sok': 'tv internett fiber bredbånd leverandør parkering parkeringskort boligark',
 'tekst': [],
 'valg': [
  ('TV og internett', 'Hva som er inkludert av TV og internett, varierer fra bolig til bolig. Der det finnes en felles avtale, bestemmer borettslaget, sameiet eller kommunen hva avtalen dekker, og du må selv registrere deg hos leverandøren. Virker ikke TV eller internett, må du kontakte leverandøren.'),
  ('Parkering', 'Parkeringskort og gjesteparkering bestilles fra styret i borettslaget eller sameiet. Du betaler selv for nytt kort.'),
  ('Legger ved boligarket', 'Vi legger ved boligarket for boligen din. Der står blant annet hvilke avtaler borettslaget eller sameiet har om TV og internett, og annen praktisk informasjon om stedet du bor.'),
 ],
 'pass': '',
 'kilde': 'Kommunens side «Praktisk hjelp med kommunal bolig»; BOL 3.1.1.'},

{'id': 'le-dodsfall', 'g': 'leie', 'tittel': 'Dødsfall hos leietaker', 'sok': 'død dødsfall dødsbo skifteattest pårørende tingrett',
 'tekst': [
  'Vi kondolerer.',
  'For å si opp leieforholdet trenger vi en skifteattest fra tingretten som viser hvem som er kontaktperson i boet. Send en kopi til oss så snart som mulig. Informasjon og skjemaer finner du på [domstol.no](%s).' % L['domstol'],
  'Når boligen er tømt, avtaler vi tid for å levere nøklene.',
 ],
 'valg': [
  ('Bodde sammen med avdøde', 'Er du ektefelle, eller barn eller barnebarn som har bodd sammen med avdøde de siste seks månedene, kan du ha rett til å overta leiekontrakten. Det gjelder også samboere som oppfyller vilkårene i husstandsfellesskapsloven. Gi beskjed til oss hvis du ønsker å bo videre.'),
  ('Husleie etter dødsfallet', 'Husleien faktureres til og med den måneden leietakeren døde. Krav etter dødsfallet rettes mot dødsboet.'),
 ],
 'pass': 'Se BOL 2.4.2 og 3.3.5.',
 'kilde': 'Kommunens side «Leiekontrakt» (dødsbo); BOL 2.4.2; husleieloven § 8-2.'},

# ---------------- ANNET ----------------
{'id': 'an-mottatt', 'g': 'annet', 'tittel': 'Mottatt, svarer senere', 'sok': 'kvittering mottatt svar senere',
 'tekst': [
  'Takk for e-posten din. Vi har mottatt henvendelsen og svarer deg innen [tidspunkt].',
 ],
 'valg': [],
 'pass': 'Bruk bare når du faktisk kan svare innen tidspunktet. Ikke send kvittering uten tidspunkt.',
 'kilde': 'Forvaltningsloven § 11 a (foreløpig svar).'},

{'id': 'an-feil-sted', 'g': 'annet', 'tittel': 'Gjelder en annen tjeneste', 'sok': 'videresend feil adresse annen tjeneste nav økonomisk sosialhjelp gjeldsrådgivning',
 'tekst': [
  'Henvendelsen din gjelder [tema], som [tjeneste] har ansvaret for.',
 ],
 'valg': [
  ('Vi har sendt den videre', 'Vi har sendt e-posten din videre dit, og de tar kontakt med deg.'),
  ('Personen må ta kontakt selv', 'Du kan kontakte dem på [kontaktinformasjon].'),
  ('Økonomisk hjelp (Nav)', 'Har du ikke penger til mat, bolig eller andre nødvendige utgifter, kan du ha rett til økonomisk hjelp fra Nav. Nav gir også råd om økonomi og gjeld. Se [sosiale tjenester hos Nav](%s).' % L['nav_sos']),
 ],
 'pass': 'Send videre når det er naturlig, og si fra til personen at du har gjort det (forvaltningsloven § 11).',
 'kilde': 'Forvaltningsloven § 11; BOL 3.1.4.'},

{'id': 'an-politi', 'g': 'annet', 'tittel': 'Henvendelse fra politiet', 'sok': 'politi politiet nøkkel tilgang opplysninger taushetsplikt forsegling plombert spaning tjenestenummer',
 'tekst': [
  'Takk for henvendelsen.',
 ],
 'valg': [
  ('Mottatt, svarer senere', 'Vi ser på saken og kommer tilbake til deg så snart vi kan.'),
  ('Nøkkel til bolig', 'Vi kan låne ut nøkkel til [adresse]. Nøkkelen leveres ut av Drift. Den som henter nøkkelen, kvitterer med navn og tjenestenummer. Nøkkelen må leveres tilbake [samme dag / innen dato].'),
  ('Kan ikke gi opplysningene', 'Opplysningene du ber om, er underlagt taushetsplikt etter forvaltningsloven § 13, og vi kan ikke gi dem ut uten at et av unntakene i forvaltningsloven § 13 b gjelder. Beskriv gjerne nærmere hva opplysningene trengs til, så vurderer vi saken på nytt.'),
  ('Gir opplysningene', 'Vi kan gi følgende opplysninger: [opplysninger].'),
  ('Ønsker å bruke en kommunal bolig', 'Henvendelser om å bruke en kommunal bolig behandles av avdelingsleder. Vi har sendt henvendelsen videre, og du blir kontaktet.'),
  ('Forseglet bolig', 'Vi går ikke inn i boligen før forseglingen er opphevet. Gi oss beskjed når den er opphevet, og hvordan nøklene leveres til oss hvis låsen er byttet.'),
 ],
 'pass': 'Følg BOL 1.2.3. Adresse er i utgangspunktet ikke taushetsbelagt, men at noen bor i kommunal bolig, røper et klientforhold og er taushetsbelagt (forvaltningsloven § 13 andre ledd). Gi derfor ikke opplysninger om hvem som bor hvor eller om leietakers forhold, med mindre det gjelder lovbrudd og er ønskelig av allmenne hensyn, eller det er nødvendig for å unngå fare for liv eller helse (§ 13 b første ledd nr. 6 og 7). Gi ikke mer enn politiet trenger. Er du usikker på avsender, ring tilbake via 02800. Nøkkel: gi beskjed i Teams-kanalen «Nøkkelhåndtering Boligkontoret + Drift» og registrer utlånet etter BOL 2.2.3. Har politiet beslutning om ransaking, skal de inn uansett; nøkkel hindrer at døren blir brutt opp. Spør politiet om leietakeren skal få beskjed, gi ikke beskjed før politiet har sagt at det er greit, og noter svaret. Skriv notat på leietakers sak: hvem, når, hva som ble gitt ut og hvorfor. Ved tvil: drøft med kolleger, fagansvarlig eller avdelingsleder.',
 'kilde': 'BOL 1.2.3; forvaltningsloven §§ 13 og 13 b.'},
{'id': 'an-fullmakt', 'g': 'annet', 'tittel': 'Henvendelse fra pårørende eller andre', 'sok': 'pårørende fullmakt verge familie på vegne av',
 'tekst': [
  'Vi har taushetsplikt og kan bare gi opplysninger om saken til den det gjelder. Skal vi kunne svare deg, trenger vi en skriftlig fullmakt fra [personen], eller dokumentasjon på at du er verge.',
 ],
 'valg': [],
 'pass': 'Gjelder også familie. Generell informasjon som står på nettsiden, kan du alltid gi.',
 'kilde': 'Forvaltningsloven § 13; BOL 3.1.1.'},
]

FELLES = [
 ('tolk', 'Tilbud om tolk (svar på norsk)', 'Trenger du tolk når du snakker med oss, kan vi bestille det. Gi beskjed når du tar kontakt.'),
 ('oversett', 'Tips om å oversette svaret', 'Svaret er på norsk. Du kan oversette det med oversettelsesfunksjonen i e-postprogrammet eller nettleseren din.\n\nThis reply is in Norwegian. You can translate it using the translate function in your email program or web browser.'),
]

# Lenker til boligbistandsmappen der hjelpeteksten nevner dokumentene uten lenke
for _m in M:
    _p = _m.get('pass', '')
    _p = _p.replace('(veiledningskortet)', '([veiledningskortet](%s))' % INT['veiledningskort'])
    _p = _p.replace('Følg veiledningskortet:', 'Følg [veiledningskortet](%s):' % INT['veiledningskort'])
    _p = _p.replace('søknad (skjema og boliglogg)', 'søknad ([skjema](%s) og [boliglogg](%s))' % (INT['skjema_bb'], INT['boliglogg']))
    _m['pass'] = _p

# Boligark: hjelpetekst om at riktig boligark kan legges ved
_BA = " Underpunktet «Legger ved boligarket»: åpne [mappen Boligark](%s), finn riktig boligark og velg «Last ned». Legg PDF-en ved e-posten. Til e-post trenger du ikke fylle ut feltene øverst; de brukes ved innflytting. Ikke trykk «Rediger» og «Lagre endringer» i SharePoint, for da endres arket for alle, og beboers navn og adresse blir liggende åpent. Må du fylle ut noe, åpne den nedlastede filen i nettleseren (Chrome eller Edge), klikk i feltene under «Fylles ut ved innflytting», skriv og lagre med Ctrl+S eller «Lagre endringer». Boligarket gir informasjon om avtaler i borettslaget eller sameiet, blant annet TV og internett, og annen generell informasjon om stedet. Lenken virker bare internt. Mangler boligarket informasjon om TV og internett, svar med den generelle teksten. Gi så beskjed til den som oppdaterer boligarkene, eller oppdater arket selv med riktig informasjon etter [Slik oppdaterer du boligarkene](%s)." % (INT['boligark'], INT['boligark_oppskrift'])
for _m in M:
    if _m['id'] in ('le-tv', 'le-praktisk'):
        _m['pass'] = (_m.get('pass', '') + _BA).strip()

# Lenker fra «BOL x.y.z» til Compilo i hjelpetekst og kilder
import compilo as _c
for _m in M:
    _m['pass'] = _c.lenk(_m.get('pass', ''))
    _m['kilde'] = _c.lenk(_m.get('kilde', ''))
