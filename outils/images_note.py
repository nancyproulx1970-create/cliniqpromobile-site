#!/usr/bin/env python3
# Partie 28 (25/12/2026) : 19 images remplacées. FR et EN.
#  - 4 nouvelles images de la note (Oui de Nancy, 25/12, 10 h 40) ;
#  - 14 images avec des données fictives (Oui de Nancy, 25/12, 10 h 42).
# À lancer APRÈS lancement_1er_janvier.py et les parties 26, 25 et 27, une fois les 19 images (liste IMG) copiées
# depuis la branche bascule-partie25-videos.
# Relecture indépendante du 25/12, 12 h 20 : carrousel de l'accueil, nom fictif anglais harmonisé, flou du code QR
# qui débordait, et dernière phrase fausse sur les reçus sans réseau (llms.txt, suite de la partie 27).
# « note-signee » montre maintenant la note prête, pas encore signée. Là où la légende parle de la confirmation ou de
# la note signée, on prend donc « note-finaliser » (l'écran de confirmation, déjà sur le site).
# Tout ou rien : un seul écart = rien n'est écrit.
import hashlib, os, sys
os.chdir(os.path.dirname(os.path.abspath(__file__)) + '/..')
IMG = {
    'img/bilan.jpg': 'b3aede6f3799fdb8c86416bee2f6416924a9abbfa2a81ff12d638ec510728dd9',
    'img/copie-note-pdf.jpg': '633c6fc27dcdf5c7e8a78b5ef7822aec084cea309ee2e664dc5b1d510dd0779b',
    'img/en/bilan.jpg': '146e2fa41b684983a9ca6592da75fd8fd301f3bcc32640d78552fc1a9a31fc83',
    'img/en/copie-note-pdf.jpg': 'dba47317c2ab5cbab8235e18aea1191c3bf06c4416c64d3c5e6ef7ae4f6e05f6',
    'img/en/note-assistant.jpg': '4998b12607cbd2b59c038a92ef723d16d543f0159df28bf9b94a09487585f894',
    'img/en/note-finaliser.jpg': 'f424b6fdd9cce714b630aee37c4a931588393345cad520308ade5235319f4114',
    'img/en/note-signee.jpg': 'd126220b3c9b351acf37263ec2cdf0c774ef583062e4457cd5835c4ff0d9614b',
    'img/en/rdv-detaille-2.jpg': '25eb62df7c9d3d465fc19a43316ce987c93a190b64157056898708850025aed5',
    'img/en/reservation-aujourdhui.jpg': '5bbc078941149ef5b07bd5387c117808cc14af25265c94f80744d693bb0b15e6',
    'img/en/reservation-lieu.jpg': '5dbfd0b22a391b4d33fe6976fd724c2b2aec45950b063268055145cd5333fd85',
    'img/en/reservation-page.jpg': '172a9055bc06a19fd263fcf2da23008454edbd4c70396ba5002c69ecf87cf572',
    'img/en/reservation-qr.jpg': '92c5f6035613a8fb09ec29b4179d8cd085d6c46a9c7027eabbe8c5229cbbf77b',
    'img/note-assistant.jpg': 'e8a6e08423997424c5fc8911e8059ba1b52d467248f4c8a48c4f3add0dfa50db',
    'img/note-finaliser.jpg': 'fe879910cc9b193cbefa5d77f18603e01ebd38f8b20bc7547d3bc7e7654b18a8',
    'img/note-signee.jpg': 'a0d2dcb9ad736eaa6bbd36947f211ee27390fd90ffe61e8879f4797b553521bc',
    'img/rdv-detaille-2.jpg': '53060f7a425f7e587f4532c5a511c4bb7fb4b383860f1fcdac9cc2e826119ba0',
    'img/reservation-aujourdhui.jpg': 'ca7647d130d86b313aeda0107ca53bf76e322f9a22b37bd642aa832c629860a3',
    'img/reservation-lieu.jpg': 'a03d4313e7ad6ac223bbed92359e441f5fcdff698d7111fefcd291a41d009a3f',
    'img/reservation-page.jpg': '7d41aac58fe569a6a504a5717ed76aace7b5c86eee826dcf56c52ac6af58bb7a',
}
CF = 'Confirmation avant de finaliser et signer une note (patient fictif)'
CE = 'Confirmation before finalizing and signing a note (fictitious patient)'
R = []
for f in ('index.html', 'logiciel-sante-mentale-a-domicile.html', 'logiciel-soins-infirmiers-a-domicile.html'):
    R.append((f, f'<img src="img/note-signee.jpg" alt="{CF}"', f'<img src="img/note-finaliser.jpg" alt="{CF}"'))
for f in ('en/index.html', 'en/home-care-nursing.html', 'en/mental-health.html'):
    R.append((f, f'<img src="../img/en/note-signee.jpg" alt="{CE}"', f'<img src="../img/en/note-finaliser.jpg" alt="{CE}"'))
S = ' width="545" height="1000" loading="lazy"><figcaption>'
for f in ('logiciel-massotherapie-a-domicile.html', 'logiciel-orthophonie-a-domicile.html'):
    a = 'Note signée et verrouillée'
    R.append((f, f'<img src="img/note-signee.jpg" alt="{a}"{S}{a}</figcaption>', f'<img src="img/note-finaliser.jpg" alt="{CF}"{S}{CF}</figcaption>'))
for f in ('en/massage-therapy.html', 'en/speech-therapy.html'):
    a = 'Signed and locked note'
    R.append((f, f'<img src="../img/en/note-signee.jpg" alt="{a}"{S}{a}</figcaption>', f'<img src="../img/en/note-finaliser.jpg" alt="{CE}"{S}{CE}</figcaption>'))
# Carrousel de l'accueil : la légende dit « Relue, signée, puis verrouillée » : écran de confirmation.
R.append(('index.html', 'data-src="img/note-signee.jpg" aria-label="La note"><img src="img/note-signee.jpg"', 'data-src="img/note-finaliser.jpg" aria-label="La note"><img src="img/note-finaliser.jpg"'))
R.append(('en/index.html', 'data-src="../img/en/note-signee.jpg" aria-label="Clinical note"><img src="../img/en/note-signee.jpg"', 'data-src="../img/en/note-finaliser.jpg" aria-label="Clinical note"><img src="../img/en/note-finaliser.jpg"'))
R.append(('llms.txt', 'une photo de soin ou un reçu de dépense est gardé sur le téléphone puis envoyé au retour du signal', 'une photo de soin est gardée sur le téléphone puis envoyée au retour du signal'))
T, err = {}, []
for f, h in IMG.items():
    if hashlib.sha256(open(f, 'rb').read()).hexdigest() != h: err.append(f'{f} : pas la nouvelle image')
for f, a, b in R:
    if f not in T: T[f] = open(f, encoding='utf-8', newline='').read()
    k = T[f].count(a)
    if k != 1: err.append(f'{f} : {k} au lieu de 1 : {a[:80]}'); continue
    T[f] = T[f].replace(a, b)
if err:
    print('ARRÊT, rien écrit :\n' + '\n'.join(err)); sys.exit(1)
for f, s in T.items(): open(f, 'w', encoding='utf-8', newline='').write(s)
print(f'OK : {len(IMG)} images, {len(R)} passages, {len(T)} fichiers.')
