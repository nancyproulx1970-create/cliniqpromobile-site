#!/usr/bin/env python3
# Partie 25 (24/12/2026) : lien « Voir la vidéo » sous 8 photos du carrousel « L'app, écran par écran ».
# À lancer APRÈS lancement_1er_janvier.py. Ne touche que index.html et en/index.html.
# Indépendant : on peut ne pas le lancer, ou le relancer (il s'arrête sans rien écrire si c'est déjà fait).
# Vidéo pas encore approuvée sur le téléphone de Nancy : la mettre dans RETENUES (les autres sortent quand même).
import os, sys
os.chdir(os.path.dirname(os.path.abspath(__file__)) + '/..')
RETENUES = set()  # ex. {'premiers-pas'} : retient la vidéo en français ET en anglais
# clé, photo FR, vidéo FR, titre FR, photo EN, vidéo EN, titre EN
L = [
 ('premiers-pas', 'img/accueil-v2.jpg', 'premiers-pas', 'Les premiers pas', '../img/en/accueil-v2.jpg', 'first-steps', 'First steps'),
 ('creneau', 'img/agenda-semaine-v2.jpg', 'trouver-un-creneau', 'Trouver un créneau', '../img/en/agenda-semaine-v2.jpg', 'find-a-time-slot', 'Find a time slot'),
 ('deplacer', 'img/rendez-vous-v2.jpg', 'deplacer-un-rendez-vous', 'Déplacer un rendez-vous', '../img/en/rendez-vous-v2.jpg', 'move-an-appointment', 'Move an appointment'),
 ('note', 'img/note-signee.jpg', 'note-de-soins', 'La note de soins', '../img/en/note-signee.jpg', 'visit-note', 'The visit note'),
 ('recu', 'img/recu.jpg', 'recu', 'Le reçu', '../img/en/recu.jpg', 'receipt', 'The receipt'),
 ('depenses', 'img/depenses.jpg', 'depenses', 'Vos dépenses', '../img/en/depenses.jpg', 'expenses', 'Your expenses'),
 ('kilometrage', 'img/kilometrage-v2.jpg', 'kilometrage', 'Le kilométrage', '../img/en/kilometrage-v2.jpg', 'mileage', 'Mileage'),
 ('reservation', 'img/reservation-qr.jpg', 'reservation-en-ligne', 'La réservation en ligne', '../img/en/reservation-qr.jpg', 'online-booking', 'Online booking'),
]
CSS = """#ecrans .ecran-video{font-size:16px;font-weight:700;color:#0B2F63;text-decoration:underline;text-underline-offset:3px;min-height:44px;display:inline-flex;align-items:center;gap:8px}
#ecrans .ecran-video svg{flex:none}
#loupe-video{position:fixed;inset:0;background:rgba(11,47,99,.94);display:none;align-items:center;justify-content:center;z-index:1001;padding:16px}
#loupe-video.ouvert{display:flex}
#loupe-video video{width:min(1100px,100%);max-height:calc(100vh - 140px);border-radius:14px;background:#0B2F63}
#loupe-video button{position:absolute;top:14px;right:14px;font:inherit;font-weight:700;font-size:17px;padding:10px 18px;border-radius:999px;border:0;background:#fff;color:#15302F;cursor:pointer}
"""
JS = """<script>
(function(){var l=document.getElementById('loupe-video');if(!l)return;var v=l.querySelector('video'),b=l.querySelector('button'),d=null;
function fermer(){if(!l.classList.contains('ouvert'))return;v.pause();v.removeAttribute('src');v.load();l.classList.remove('ouvert');if(d)d.focus();}
document.querySelectorAll('#ecrans .ecran-video').forEach(function(a){a.addEventListener('click',function(e){if(e.ctrlKey||e.metaKey||e.shiftKey)return;e.preventDefault();d=a;v.src=a.getAttribute('href');l.setAttribute('aria-label',a.dataset.titre);l.classList.add('ouvert');b.focus();var p=v.play();if(p&&p.catch)p.catch(function(){});});});
b.addEventListener('click',fermer);l.addEventListener('click',function(e){if(e.target===l)fermer();});
document.addEventListener('keydown',function(e){if(!l.classList.contains('ouvert'))return;if(e.key==='Escape')fermer();else if(e.key==='Tab'){e.preventDefault();(document.activeElement===b?v:b).focus();}});})();
</script>
"""
IC = '<svg width="20" height="20" viewBox="0 0 24 24" fill="#0B2F63" aria-hidden="true"><path d="M12 2a10 10 0 100 20 10 10 0 000-20zm-2 14.500v-9l6 4.500z"/></svg>'
erreurs, sortie = [], {}
def un(s, avant, apres, f):
    if s.count(avant) != 1:
        erreurs.append(f'{f} : {s.count(avant)} au lieu de 1 : {avant[:70]}'); return s
    return s.replace(avant, apres)
for f, iph, ivi, iti, base, mot, ferme in (('index.html', 1, 2, 3, 'video/ecrans/', 'Voir la vidéo', 'Fermer'), ('en/index.html', 4, 5, 6, '../video/ecrans/en/', 'Watch the video', 'Close')):
    s = open(f, encoding='utf-8', newline='').read()
    if 'loupe-video' in s:
        print(f'{f} : déjà fait, rien écrit.'); sys.exit(0)
    for x in L:
        if x[0] in RETENUES: continue
        ch = base + x[ivi] + '.mp4'
        if not os.path.isfile(os.path.normpath(os.path.join(os.path.dirname(f), ch))): erreurs.append(f'{f} : vidéo absente {ch}')
        i = s.find(f'data-src="{x[iph]}"'); j = s.find('</figcaption>', i)
        if i < 0 or s.count(f'data-src="{x[iph]}"') != 1 or j < 0 or '</figure>' in s[i:j]:
            erreurs.append(f'{f} : photo introuvable ou en double : {x[iph]}'); continue
        s = s[:j] + f'<a class="ecran-video" href="{ch}" data-titre="{x[iti]}" aria-label="{mot} : {x[iti]}">{IC}{mot}</a>'.replace(' : ' if ferme == 'Close' else '\0', ': ') + s[j:]
    s = un(s, '#loupe-ecran{position:fixed', CSS + '#loupe-ecran{position:fixed', f)
    s = un(s, '<div id="loupe-ecran"', f'<div id="loupe-video" role="dialog" aria-modal="true"><button type="button">{ferme}</button><video controls playsinline preload="none"></video></div>\n<div id="loupe-ecran"', f)
    s = un(s, '</script>\n</section>\n<section id="videos"', '</script>\n' + JS + '</section>\n<section id="videos"', f)
    sortie[f] = s
if erreurs:
    print('ARRÊT, rien écrit :\n' + '\n'.join(erreurs)); sys.exit(1)
for f, s in sortie.items(): open(f, 'w', encoding='utf-8', newline='').write(s)
print(f'OK : {len([x for x in L if x[0] not in RETENUES])} vidéos par langue.')
