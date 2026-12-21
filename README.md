# E-postsvar Boligkontoret

Verktøy for å sette sammen svar på henvendelser til Boligkontorets felles e-post, Lørenskog kommune.

- `index.html` er appen. Den bygges fra `kilde/data.py` (tekstbanken) og `kilde/mal.html`.
- Endre tekst i `kilde/data.py`, kjør `python3 kilde/bygg.py`, og send inn begge filene.
- `bostotte.html` er oppslagsarket om bostøtte for saksbehandlere. Det bygges fra `kilde/bostotte_data.py` med `python3 kilde/bygg_bostotte.py`.
- `signatur.html` lager e-postsignaturen «Bolig – med lenker» ferdig utfylt. Den bygges fra `kilde/signatur_mal.html` med `python3 kilde/bygg_telefon.py`. Lenker og telefonnumre står øverst i skriptet i malen. Ingenting som skrives inn, lagres.
- Ingen personopplysninger.

## Nytt siden sist

`nytt.txt` styrer meldingen i den gule stripen og listen «Nytt siden sist» nederst på begge sidene.
Én endring per linje, nyeste øverst, med dato først: `9.12.2026 Kort beskrivelse`.
Øverste linje vises i stripen hos dem som har verktøyet åpent. Linjer som begynner med `#`, vises ikke.
Fila kan redigeres direkte på github.com (blyanten), og endringen er ute etter et par minutter.

## Engelsk versjon
Engelske tekster ligger i `kilde/data_en.py`, med samme rekkefølge som i `data.py`. `kilde/en_kilde.json` husker hvilken norsk tekst hver oversettelse bygger på. Endres en norsk tekst, skriver `bygg.py` ut «ENGELSK KAN VÆRE UTDATERT», og appen viser en advarsel når den engelske teksten brukes. Når den engelske er rettet: `python3 kilde/bygg.py --en-ok <modul-id>`.
