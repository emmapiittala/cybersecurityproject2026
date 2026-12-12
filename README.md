# cybersecurityproject2026
* [Screenshots](cybersecurityproject/screenshots)


<h1>Mitä sovelluksessa voi tehdä?</h1>
Matti ja Maija tappelevat aina kumpi on siivonnut mitäkin. Tällä ohjelmalla Matti ja Maija voivat pitää kirjaa siitä kumpi on siivonnut mitäkin. 


<h1>Miten sovellusta voi käyttää?</h1>

- Kopioi projektin linkki oikealta ylhäältä painamalla vihreätä Code-nappia > HTTPS > ota linkki talteen Clonesta tai kopioi;
```bash
https://github.com/emmapiittala/cybersecurityproject2026.git
```

- Avaa komentorivi ja kloonaa projekti komennolla: git clone sekä perään linkki. 
Näin sinulle pitäisi asentua Cleaning-projektini. 
```bash 
git clone https://github.com/emmapiittala/cybersecurityproject2026.git
```

- Siirry oikeaan kansioon cd cybersecurityproject2026/cybersecurityproject
```bash
cd cybersecurityproject2026/cybersecurityproject
```

- Varmista että sinulla on tarvittavat python- ja Django-versiot kurssin ohjeiden mukaan. Itse käytin Python 3.15.2 ja Django 6.1.3
```bash
https://cybersecuritybase.mooc.fi/installation-guide
```

- Luo tietokanta:
```bash
python3 manage.py migrate
```

- Luo ylläpitäjätunnukset:
```bash
python3 manage.py createsuperuser
```
Lisää käyttäjänimi, sähköpostin voit jättää tyhjäksi, keksi salasana ja syötä salasana uudestaan.

- Kirjoita komentoriville: python3 manage.py runserver <br>
Komentoriville pitäisi nyt ilmestyä linkki  http://127.0.0.1:8000/. **Älä käytä tätä, vaan käytä alla olevia listattuja linkkejä!** 
```bash
python3 manage.py runserver
```

- Menemällä osoitteeseen 
```bash
http://127.0.0.1:8000/admin/
```
Kirjaudu sisään äskön luomillasi tunnuksilla. Pääset luomaan uusia käyttäjiä 'add users'-kohdassa, suosittelen luomaan ainakin kaksi käyttäjää.

- Pääset kirjautumaan sisään eri käyttäjillä
```bash
http://127.0.0.1:8000/accounts/login/
```

- Näet kaikki siivoukset ja pääset lisäämään tekemiäsi siivouksia
```bash
http://127.0.0.1:8000/cleaning/
```


