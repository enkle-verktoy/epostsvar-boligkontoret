import json, sys, shutil, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import data
from datetime import datetime
from zoneinfo import ZoneInfo
_n = datetime.now(ZoneInfo('Europe/Oslo'))
VERSJON = f'Tekstbank e-postsvar Boligkontoret, oppdatert {_n.day}.{_n.month}.{_n.year} kl. {_n:%H.%M}.'
d = {'grupper': data.GRUPPER, 'moduler': [{'id':m['id'],'g':m['g'],'tittel':m['tittel'],'sok':m['sok'],'tekst':m['tekst'],'valg':m['valg'],'pass':m['pass'],'kilde':m['kilde']} for m in data.M],
     'felles': data.FELLES, 'versjon': VERSJON}
html = open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'mal.html')).read().replace('__DATA__', json.dumps(d, ensure_ascii=False)).replace('</body>', open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'oppdater.html')).read().replace('__STEMPEL__', _n.strftime('%Y%m%d%H%M%S')) + '</body>')
UT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')
open(os.path.join(UT,'index.html'),'w').write(html)
print('ok', len(html))
