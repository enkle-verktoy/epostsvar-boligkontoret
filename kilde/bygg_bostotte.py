import json, os, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
import bostotte_data as d
from datetime import datetime
from zoneinfo import ZoneInfo
_n = datetime.now(ZoneInfo('Europe/Oslo'))
data = {'grupper': d.GRUPPER, 'q': d.Q,
        'versjon': f'Bostøtte: oppslag for saksbehandlere, oppdatert {_n.day}.{_n.month}.{_n.year} kl. {_n:%H.%M}. Bygger på Husbankens veileder i regelverk for bostøtte (sist oppdatert {d.VEILEDER_DATO}) og BOL 2.5.5. Satser og regler endres: kontroller mot veilederen.'}
html = open(os.path.join(H, 'bostotte_mal.html')).read().replace('__DATA__', json.dumps(data, ensure_ascii=False)).replace('</body>', open(os.path.join(H, 'oppdater.html')).read().replace('__STEMPEL__', _n.strftime('%Y%m%d%H%M%S')) + '</body>')
open(os.path.join(H, '..', 'bostotte.html'), 'w').write(html)
print('ok', len(d.Q), 'spørsmål')

# Delt versjon til eksterne (for eksempel Husbanken): uten faner, varsel og lenker som krever kommunens innlogging.
import re
INTERN = re.compile(r'\[([^\]]+)\]\((https?://(?:x09\.ksx\.no|[^)/]*sharepoint\.com)[^)]*)\)')
def rens(x):
    if isinstance(x, str): return INTERN.sub(r'\1', x)
    if isinstance(x, list): return [rens(y) for y in x]
    return x
q_delt = []
for q in d.Q:
    q = [rens(f) for f in q]
    if isinstance(q[5], str) and re.search(r'x09\.ksx\.no|sharepoint\.com', q[5]): q[5] = ''
    q_delt.append(q)
data_delt = {'grupper': d.GRUPPER, 'q': q_delt,
        'versjon': f'Oppdatert {_n.day}.{_n.month}.{_n.year}. Bygger på Husbankens veileder i regelverk for bostøtte (sist oppdatert {d.VEILEDER_DATO}). Satser og regler endres: kontroller mot veilederen.'}
mal = open(os.path.join(H, 'bostotte_mal.html')).read()
mal = re.sub(r'<nav class="faner">.*?</nav>\n', '', mal, flags=re.S)
mal = re.sub(r'<link rel="manifest"[^>]*>\n?', '', mal)
mal = mal.replace('<h1>Bostøtte: oppslag for saksbehandlere</h1>', '<h1>Bostøtte: oppslag for saksbehandlere i Lørenskog kommune</h1>')
mal = re.sub(r'(<header>\s*<h1>[^<]*</h1>\s*)<p>.*?</p>', r'\1<p>Laget av Boligkontoret i Lørenskog kommune som oppslagsverk for egne saksbehandlere. Korte svar fra Husbankens veileder i regelverk for bostøtte, tilpasset vår praksis. «BOL» viser til Boligkontorets interne rutiner.</p>', mal, flags=re.S)
html_delt = mal.replace('__DATA__', json.dumps(data_delt, ensure_ascii=False))
open(os.path.join(H, '..', 'bostotte-delt.html'), 'w').write(html_delt)
print('ok bostotte-delt.html')
