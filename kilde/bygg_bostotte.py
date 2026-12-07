import json, os, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
import bostotte_data as d
data = {'grupper': d.GRUPPER, 'q': d.Q,
        'versjon': f'Bostøtte: oppslag for saksbehandlere, versjon 2, 7.12.2026. Bygger på Husbankens veileder i regelverk for bostøtte (sist oppdatert {d.VEILEDER_DATO}) og BOL 2.5.5. Satser og regler endres: kontroller mot veilederen.'}
html = open(os.path.join(H, 'bostotte_mal.html')).read().replace('__DATA__', json.dumps(data, ensure_ascii=False))
open(os.path.join(H, '..', 'bostotte.html'), 'w').write(html)
print('ok', len(d.Q), 'spørsmål')
