#!/usr/bin/env python3
# Partie 25 (24/12/2026) : nouvelles vidéos dans la page « écran par écran »
# (visite-application.html et en/app-tour.html), où mènent déjà les liens du carrousel de l'accueil.
# À lancer APRÈS lancement_1er_janvier.py. Script à part : on peut ne pas le lancer.
# Vidéo pas encore approuvée sur le téléphone de Nancy : sa clé dans RETENUES (retirée en FR et en EN).
import os, sys
os.chdir(os.path.dirname(os.path.abspath(__file__)) + '/..')
RETENUES = set()  # ex. {'premiers-pas'}
# clé, section FR, vidéo FR, titre FR, section EN, vidéo EN, titre EN, où ('photos', 'remplacer', 'apres')
L = [
 ('creneau', 'agenda', 'trouver-un-creneau', 'Trouver un créneau', 'schedule', 'find-a-time-slot', 'Find a time slot', 'photos'),
 ('deplacer', 'rendez-vous', 'deplacer-un-rendez-vous', 'Déplacer un rendez-vous', 'appointment', 'move-an-appointment', 'Move an appointment', 'photos'),
 ('note', 'note', 'note-de-soins', 'La note de soins', 'note', 'visit-note', 'The visit note', 'photos'),
 ('recu', 'recu', 'recu', 'Le reçu', 'receipt', 'receipt', 'The receipt', 'remplacer'),
 ('depenses', 'depenses', 'depenses', 'Vos dépenses', 'expenses', 'expenses', 'Your expenses', 'photos'),
 ('kilometrage', 'kilometrage', 'kilometrage', 'Le kilométrage', 'mileage', 'mileage', 'Mileage', 'photos'),
 ('tracabilite', 'sterilisation', 'tracabilite-instruments', 'La traçabilité des instruments stérilisés', 'sterilization', 'instrument-traceability', 'Sterilized instrument traceability', 'photos'),
 ('reservation', 'reservation', 'reservation-en-ligne', 'La réservation en ligne', 'online-booking', 'online-booking', 'Online booking', 'photos'),
 ('premiers-pas', 'parametres', 'premiers-pas', 'Les premiers pas', 'settings', 'first-steps', 'First steps', 'apres'),
]
erreurs, sortie = [], {}
FIG = '<figure class="video-ecran"'
for f, sec, vid, tit, base, mot in (('visite-application.html', 1, 2, 3, 'video/ecrans/', 'En vidéo : '), ('en/app-tour.html', 4, 5, 6, '../video/ecrans/en/', 'Video: ')):
    s = open(f, encoding='utf-8', newline='').read()
    if 'video/ecrans/' in s:
        print(f'{f} : déjà fait, rien écrit.'); sys.exit(0)
    for x in L:
        if x[0] in RETENUES: continue
        for ext in ('.mp4', '.jpg'):
            if not os.path.isfile(os.path.normpath(os.path.join(os.path.dirname(f), base + x[vid] + ext))): erreurs.append(f'{f} : fichier absent {base + x[vid] + ext}')
        o = f'<section class="ecran" id="{x[sec]}">'
        if s.count(o) != 1: erreurs.append(f'{f} : {s.count(o)} au lieu de 1 : {o}'); continue
        a = s.index(o); b = s.index('</section>', a); c = s[a:b]
        fig = (FIG + ' style="margin:8px auto 4px;max-width:640px"><video src="' + base + x[vid] + '.mp4" poster="' + base + x[vid] + '.jpg" controls preload="none" playsinline width="1920" height="1080" '
               'style="width:100%;height:auto;border-radius:18px;background:#0B2F63" aria-label="' + x[tit] + '"></video><figcaption style="font-weight:700;color:#0E5E5C;margin-top:6px">' + mot + x[tit] + '</figcaption></figure>')
        n, voulu = c.count(FIG), 0 if x[7] == 'photos' else 1
        h = c.find('<h3>')
        if n != voulu or h < 0: erreurs.append(f'{f} #{x[sec]} : {n} vidéo(s) au lieu de {voulu}'); continue
        if x[7] == 'remplacer':
            i = c.index(FIG); j = c.index('</figure>', i) + 9
            c = c[:i] + fig + c[j:]
        else:
            c = c[:h] + fig + c[h:]
        s = s[:a] + c + s[b:]
    sortie[f] = s
if erreurs:
    print('ARRÊT, rien écrit :\n' + '\n'.join(erreurs)); sys.exit(1)
for f, s in sortie.items(): open(f, 'w', encoding='utf-8', newline='').write(s)
print(f'OK : {len([x for x in L if x[0] not in RETENUES])} vidéos par langue.')
