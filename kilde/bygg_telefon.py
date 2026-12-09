import json, os, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
import telefon_data as d
from datetime import datetime
from zoneinfo import ZoneInfo
_n = datetime.now(ZoneInfo('Europe/Oslo'))
data = {'grupper': d.GRUPPER, 'q': d.Q,
        'versjon': f'Telefon: oppslag for Boligkontoret, oppdatert {_n.day}.{_n.month}.{_n.year} kl. {_n:%H.%M}. Bygger på BOL 3.1.1 Henvendelser til Boligkontoret og tekstbanken for e-postsvar.'}
mal = open(os.path.join(H, 'bostotte_mal.html')).read()
bytt = [
 ('<title>Bostøtte: oppslag for saksbehandlere</title>', '<title>Telefon: oppslag for Boligkontoret</title>'),
 ('<h1>Bostøtte: oppslag for saksbehandlere</h1>', '<h1>Telefon: oppslag for Boligkontoret</h1>'),
 ('<p>Korte svar fra Husbankens veileder i regelverk for bostøtte og BOL 2.5.5. Sjekk veilederen ved tvil.</p>', '<p>Korte svar når noen ringer. Bygger på BOL 3.1.1 Henvendelser til Boligkontoret. Er du i tvil, ta beskjed og si at noen ringer tilbake.</p>'),
 ('placeholder="Søk, for eksempel student, bokollektiv, folkeregistrert, inntektsgrense, klage"', 'placeholder="Søk, for eksempel husleie, nøkkel, startlån, klage, veggedyr"'),
 ('Les i veilederen</a>', 'Åpne kilden</a>'),
 ('Ingen treff. Prøv et annet ord, eller søk i <a href="https://www.husbanken.no/kommune/bostotte/veileder-i-regelverk-for-bostotte/" target="_blank" rel="noopener">veilederen</a>.', 'Ingen treff. Prøv et annet ord, eller se <a href="https://x09.ksx.no/system.php?item=34371&amp;ok=pjzhfvtb2rn0d8w" target="_blank" rel="noopener">BOL 3.1.1</a> i Compilo.'),
]
for a, b in bytt:
    assert a in mal, a
    mal = mal.replace(a, b)
import re
mal = re.sub(r'<nav class="faner">.*?</nav>', '<nav class="faner"><a href="./">E-postsvar</a><a class="aktiv" aria-current="page" href="telefon.html">Telefon</a><a href="bostotte.html">Bostøtte</a></nav>', mal, flags=re.S)
html = mal.replace('__DATA__', json.dumps(data, ensure_ascii=False)).replace('</body>', open(os.path.join(H, 'oppdater.html')).read().replace('__STEMPEL__', _n.strftime('%Y%m%d%H%M%S')) + '</body>')
open(os.path.join(H, '..', 'telefon.html'), 'w').write(html)
print('ok', len(d.Q), 'spørsmål')
