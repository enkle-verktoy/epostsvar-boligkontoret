import json, sys, shutil, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import data, data_en, hashlib
from datetime import datetime
from zoneinfo import ZoneInfo
_n = datetime.now(ZoneInfo('Europe/Oslo'))
VERSJON = f'Tekstbank e-postsvar Boligkontoret, oppdatert {_n.day}.{_n.month}.{_n.year} kl. {_n:%H.%M}.'
_hp = os.path.join(os.path.dirname(os.path.abspath(__file__)),'en_kilde.json')
_h = json.load(open(_hp)) if os.path.exists(_hp) else {}
_ok = sys.argv[sys.argv.index('--en-ok')+1:] if '--en-ok' in sys.argv else []
def _no(m): return hashlib.md5(json.dumps([m['tekst'], [v[1] for v in m['valg']]], ensure_ascii=False).encode()).hexdigest()
def _en(m):
    e = data_en.EN.get(m['id'])
    if not e: print('MANGLER ENGELSK:', m['id']); return None
    if len(e['tekst']) != len(m['tekst']) or len(e['valg']) != len(m['valg']):
        print('ENGELSK HAR FEIL ANTALL AVSNITT:', m['id']); return None
    h = _no(m)
    if m['id'] not in _h or m['id'] in _ok or 'alle' in _ok: _h[m['id']] = h
    ut = h != _h[m['id']]
    if ut: print('ENGELSK KAN VÆRE UTDATERT:', m['id'], '(kjør med --en-ok', m['id'], 'når den er oppdatert)')
    return {'tekst': e['tekst'], 'valg': e['valg'], 'utdatert': ut}
d = {'grupper': data.GRUPPER, 'moduler': [{'id':m['id'],'g':m['g'],'tittel':m['tittel'],'sok':m['sok'],'tekst':m['tekst'],'valg':m['valg'],'pass':m['pass'],'kilde':m['kilde'],'en':_en(m)} for m in data.M],
     'felles': data.FELLES, 'felles_en': data_en.FELLES_EN, 'versjon': VERSJON}
html = open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'mal.html')).read().replace('__DATA__', json.dumps(d, ensure_ascii=False)).replace('</body>', open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'oppdater.html')).read().replace('__STEMPEL__', _n.strftime('%Y%m%d%H%M%S')) + '</body>')
json.dump(_h, open(_hp,'w'), indent=0)
UT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')
open(os.path.join(UT,'index.html'),'w').write(html)
print('ok', len(html))
