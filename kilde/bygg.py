import json, sys, shutil, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import data
VERSJON = 'Tekstbank e-postsvar Boligkontoret, versjon 11, 7.12.2026 kl. 15.50 Teksten endres i tekstbanken, ikke her.'
d = {'grupper': data.GRUPPER, 'moduler': [{'id':m['id'],'g':m['g'],'tittel':m['tittel'],'sok':m['sok'],'tekst':m['tekst'],'valg':m['valg'],'pass':m['pass'],'kilde':m['kilde']} for m in data.M],
     'felles': data.FELLES, 'versjon': VERSJON}
html = open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'mal.html')).read().replace('__DATA__', json.dumps(d, ensure_ascii=False))
UT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')
open(os.path.join(UT,'index.html'),'w').write(html)
print('ok', len(html))
