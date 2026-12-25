#!/usr/bin/env python3
# Partie 28 (25/12/2026) : nouvelles images de la note (Oui de Nancy, 25/12, 10 h 40). FR et EN.
# À lancer APRÈS lancement_1er_janvier.py et les parties 26, 25 et 27, une fois les 4 images copiées depuis la branche :
#   img/note-signee.jpg  img/note-assistant.jpg  img/en/note-signee.jpg  img/en/note-assistant.jpg
# « note-signee » montre maintenant la note prête, pas encore signée. Là où la légende parle de la confirmation ou de
# la note signée, on prend donc « note-finaliser » (l'écran de confirmation, déjà sur le site).
# Tout ou rien : un seul écart = rien n'est écrit.
import hashlib, os, sys
os.chdir(os.path.dirname(os.path.abspath(__file__)) + '/..')
IMG = {
    'img/note-signee.jpg': 'a0d2dcb9ad736eaa6bbd36947f211ee27390fd90ffe61e8879f4797b553521bc',
    'img/note-assistant.jpg': 'e8a6e08423997424c5fc8911e8059ba1b52d467248f4c8a48c4f3add0dfa50db',
    'img/en/note-signee.jpg': 'd126220b3c9b351acf37263ec2cdf0c774ef583062e4457cd5835c4ff0d9614b',
    'img/en/note-assistant.jpg': '4998b12607cbd2b59c038a92ef723d16d543f0159df28bf9b94a09487585f894',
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
print(f'OK : 4 images, {len(R)} passages, {len(T)} pages.')
