# Bygger oppslagssidene telefon.html og enkeltvedtak.html fra bostotte_mal.html, og signatur.html fra signatur_mal.html.
import json, os, re, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
from datetime import datetime
from zoneinfo import ZoneInfo
_n = datetime.now(ZoneInfo('Europe/Oslo'))
FANER = [('./', 'E-postsvar'), ('telefon.html', 'Telefon'), ('bostotte.html', 'Bostøtte'), ('enkeltvedtak.html', 'Enkeltvedtak'), ('signatur.html', 'Signatur')]
OK311 = 'https://x09.ksx.no/system.php?item=34371&amp;ok=pjzhfvtb2rn0d8w'

def faner(aktiv):
    return '<nav class="faner">' + ''.join(
        f'<a class="aktiv" aria-current="page" href="{h}">{t}</a>' if t == aktiv else f'<a href="{h}">{t}</a>' for h, t in FANER) + '</nav>'

SIDER = [
 dict(modul='telefon_data', fil='telefon.html', fane='Telefon', tittel='Telefon: oppslag for Boligkontoret',
      ingress='Korte svar når noen ringer. Bygger på BOL 3.1.1 Henvendelser til Boligkontoret. Er du i tvil, ta beskjed og si at noen ringer tilbake.',
      sok='Søk, for eksempel husleie, nøkkel, startlån, klage, veggedyr',
      ingen=f'Ingen treff. Prøv et annet ord, eller se <a href="{OK311}" target="_blank" rel="noopener">BOL 3.1.1</a> i Compilo.',
      versjon='Telefon: oppslag for Boligkontoret, oppdatert {d}. Bygger på BOL 3.1.1 Henvendelser til Boligkontoret og tekstbanken for e-postsvar.'),
 dict(modul='enkeltvedtak_data', fil='enkeltvedtak.html', fane='Enkeltvedtak', tittel='Enkeltvedtak: boligbistand etter boligsosialloven',
      ingress='Utkast. Saksbehandling av anmodning om boligbistand etter boligsosialloven §§ 6 og 7. Gule felt er ikke avklart ennå.',
      sok='Søk, for eksempel anmodning, vurdering, begrunnelse, klage, Statsforvalteren',
      ingen='Ingen treff. Prøv et annet ord, eller les <a href="https://lovdata.no/lov/2022-12-20-121" target="_blank" rel="noopener">boligsosialloven</a>.',
      versjon='Enkeltvedtak: boligbistand etter boligsosialloven, utkast oppdatert {d}. Bygger på boligsosialloven, forvaltningsloven, veiledningskortet for boligbistand og Statsforvalterens materiell.'),
]

for side in SIDER:
    d = __import__(side['modul'])
    dato = f'{_n.day}.{_n.month}.{_n.year} kl. {_n:%H.%M}'
    data = {'grupper': d.GRUPPER, 'q': d.Q, 'versjon': side['versjon'].format(d=dato)}
    mal = open(os.path.join(H, 'bostotte_mal.html')).read()
    bytt = [
     ('<title>Bostøtte: oppslag for saksbehandlere</title>', f"<title>{side['tittel']}</title>"),
     ('<h1>Bostøtte: oppslag for saksbehandlere</h1>', f"<h1>{side['tittel']}</h1>"),
     ('<p>Korte svar fra Husbankens veileder i regelverk for bostøtte og BOL 2.5.5. Sjekk veilederen ved tvil.</p>', f"<p>{side['ingress']}</p>"),
     ('placeholder="Søk, for eksempel student, bokollektiv, folkeregistrert, inntektsgrense, klage"', f'placeholder="{side["sok"]}"'),
     ('Les i veilederen</a>', 'Åpne kilden</a>'),
     ('Ingen treff. Prøv et annet ord, eller søk i <a href="https://www.husbanken.no/kommune/bostotte/veileder-i-regelverk-for-bostotte/" target="_blank" rel="noopener">veilederen</a>.', side['ingen']),
    ]
    for a, b in bytt:
        assert a in mal, a
        mal = mal.replace(a, b)
    mal = re.sub(r'<nav class="faner">.*?</nav>', faner(side['fane']), mal, flags=re.S)
    html = mal.replace('__DATA__', json.dumps(data, ensure_ascii=False)).replace('</body>', open(os.path.join(H, 'oppdater.html')).read().replace('__STEMPEL__', _n.strftime('%Y%m%d%H%M%S')) + '</body>')
    open(os.path.join(H, '..', side['fil']), 'w').write(html)
    print('ok', side['fil'], len(d.Q), 'spørsmål')

# Signatur: fast side, bare fanene og oppdateringsstripen settes inn.
mal = open(os.path.join(H, 'signatur_mal.html')).read()
mal = re.sub(r'<nav class="faner">.*?</nav>', faner('Signatur'), mal, flags=re.S)
html = mal.replace('</body>', open(os.path.join(H, 'oppdater.html')).read().replace('__STEMPEL__', _n.strftime('%Y%m%d%H%M%S')) + '</body>')
open(os.path.join(H, '..', 'signatur.html'), 'w').write(html)
print('ok signatur.html')
