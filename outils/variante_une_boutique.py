#!/usr/bin/env python3
# Variante « UNE SEULE BOUTIQUE EN LIGNE » de la bascule du 1er janvier (EXAMEN_JOUR_J, B0.3 bis).
# Écrite le 21/12/2026. À lancer APRÈS outils/lancement_1er_janvier.py, et seulement si une des deux
# fiches ne répond pas publiquement le 1er (B0.3) :
#     python outils/variante_une_boutique.py android     # seule Google Play est en ligne
#     python outils/variante_une_boutique.py ios         # seul l'App Store est en ligne
# Pour la boutique ABSENTE : le gros bouton du haut de l'accueil disparaît ; les cartes redeviennent
# « bientôt » SANS LIEN ; les phrases qui nomment les deux boutiques nomment la seule en ligne.
# Règle : JAMAIS un lien vers une fiche qui ne répond pas. Le script s'arrête et ne laisse rien à moitié
# si un lien de la boutique absente reste quelque part.
# Quand la 2e boutique arrive : relancer lancement_1er_janvier.py sur une copie propre (les deux).
import glob, os, re, sys

os.chdir(os.path.dirname(os.path.abspath(__file__)) + '/..')
if len(sys.argv) != 2 or sys.argv[1] not in ('android', 'ios'):
    sys.exit('usage : variante_une_boutique.py android|ios  (la boutique EN LIGNE)')
EN_LIGNE = sys.argv[1]
ABSENT_URL = r'https://apps\.apple\.com/ca/app/id6832005545' if EN_LIGNE == 'android' else r'https://play\.google\.com/store/apps/details\?id=ca\.cliniqpromobile\.app'
# Chemins toujours avec « / » (sous Windows, glob rend « en\\index.html » : la langue était mal lue).
fichiers = [x.replace(os.sep, '/') for x in glob.glob('*.html') + glob.glob('en/*.html')] + ['llms.txt', 'js/aide.js']
erreurs, compte = [], {'bouton_haut': 0, 'carte': 0, 'phrase': 0}
TEXTES = {}   # audit du 22/12 : tout en mémoire ; rien n'est écrit si une seule vérification échoue
REMETTRE = ('Rien n\'a été écrit par la variante. Pour revenir aux deux boutiques plus tard : relancer '
            'lancement_1er_janvier.py sur une copie propre (voir l\'en-tête).')

# Phrases qui nomment les deux boutiques -> la seule en ligne (FR puis EN).
if EN_LIGNE == 'android':
    PHRASES = [
        ("Google Play et l'App Store", "Google Play (l'App Store suivra bientôt)"),
        ("Google Play et l&#x27;App Store", "Google Play (l&#x27;App Store suivra bientôt)"),
        ("Google Play et l’App Store", "Google Play (l’App Store suivra bientôt)"),
        ("Google Play and the App Store", "Google Play (the App Store is coming soon)"),
        ("(Google Play et App Store)", "(Google Play ; App Store bientôt)"),
        ("(Google Play and App Store)", "(Google Play; App Store coming soon)"),
        # Partie 3 (FAQ « Installer ») :
        ("dans Google Play ou dans l'App Store", "dans Google Play (bientôt dans l'App Store)"),
        ("dans Google Play ou dans l&#x27;App Store", "dans Google Play (bientôt dans l&#x27;App Store)"),
        ("dans Google Play ou dans l’App Store", "dans Google Play (bientôt dans l’App Store)"),
        ("on Google Play or the App Store", "on Google Play (App Store coming soon)"),
        # 22/12 : l'abonnement dans l'app iPhone n'existe pas tant que l'App Store n'est pas en ligne
        # (partie 8 de la bascule, et la phrase des prix Apple déjà publiée dans tarifs).
        (" Sur iPhone et iPad, vous pouvez aussi vous abonner dans l'application.", ""),
        (" Sur iPhone et iPad, vous pouvez aussi vous abonner dans l&#x27;application.", ""),
        (" On iPhone and iPad, you can also subscribe in the app.", ""),
        ("Sur iPhone et iPad, vous pouvez aussi vous abonner dans l'application, par l'App Store,",
         "Sur iPhone et iPad (bientôt), vous pourrez aussi vous abonner dans l'application, par l'App Store,"),
        ("On iPhone and iPad, you can also subscribe in the app, through the App Store,",
         "On iPhone and iPad (coming soon), you'll also be able to subscribe in the app, through the App Store,"),
        # Audit du 22/12 : la fenêtre iPhone (partie 8, C4) et la note des prix Apple.
        (" (sur iPhone et iPad\u00a0: «\u00a0Abonnement requis\u00a0»)", ""),
        (" (on iPhone and iPad: “Subscription required”)", ""),
        ("Si vous vous abonnez dans l'application sur iPhone ou iPad, par l'App Store, le prix est de",
         "Bientôt sur iPhone et iPad&nbsp;: si vous vous abonnez dans l'application, par l'App Store, le prix sera de"),
        ("If you subscribe in the app on iPhone or iPad, through the App Store, the price is",
         "Coming soon on iPhone and iPad: if you subscribe in the app, through the App Store, the price will be"),
        # Partie 10 de la bascule (EN ATTENTE du oui de Nancy, 22/12) : la phrase des appareils, et les deux
        # précisions iPhone de la FAQ « fin de l'essai » (sans objet tant que l'app n'est pas dans l'App Store).
        ("iPhone, iPad et Android", "Android (bientôt sur iPhone et iPad)"),
        ("iPhone, iPad and Android", "Android (coming soon on iPhone and iPad)"),
        (" Sur iPhone et iPad, ce compte à rebours ne s'affiche pas\u00a0: l'avis vous arrive par courriel avant la fin de l'essai.", ""),
        (" Sur iPhone et iPad, ce compte à rebours ne s&#x27;affiche pas\u00a0: l&#x27;avis vous arrive par courriel avant la fin de l&#x27;essai.", ""),
        (" Sur iPhone et iPad, ce message commence par «\u00a0Création désactivée sur ce compte.\u00a0» au lieu de «\u00a0Votre essai est terminé.\u00a0»", ""),
        (" On iPhone and iPad, this countdown isn't shown: the notice comes by email before your trial ends.", ""),
        (" On iPhone and iPad, this countdown isn&#x27;t shown: the notice comes by email before your trial ends.", ""),
        (" On iPhone and iPad, the message reads “Creating is turned off for this account. Your records remain viewable and exportable.”", ""),
        # 22/12 (répétition de la partie 10) : la FAQ des soins infirmiers (visible + JSON-LD) disait encore l'app
        # offerte sur iPhone ou iPad au présent.
        ("CliniQ Pro est offerte sur Android et sur iPhone ou iPad,", "CliniQ Pro est offerte sur Android (bientôt sur iPhone et iPad),"),
        # Examen du 22/12 : FAQ de l'accueil « Est-ce que ça marche sur iPhone ? » (partie 10, C11 ; visible + JSON-LD).
        ("CliniQ Pro est offerte sur Android, iPhone et iPad,", "CliniQ Pro est offerte sur Android (bientôt sur iPhone et iPad),"),
        ("CliniQ Pro is available on Android, iPhone and iPad,", "CliniQ Pro is available on Android (coming soon on iPhone and iPad),"),
    ]
    CARTE = {('fr', 'iPhone et iPad'): "iPhone et iPad · bientôt sur", ('en', 'iPhone and iPad'): "iPhone and iPad · coming soon on"}
else:
    PHRASES = [
        ("Google Play et l'App Store", "l'App Store (Google Play suivra bientôt)"),
        ("Google Play et l&#x27;App Store", "l&#x27;App Store (Google Play suivra bientôt)"),
        ("Google Play et l’App Store", "l’App Store (Google Play suivra bientôt)"),
        ("Google Play and the App Store", "the App Store (Google Play is coming soon)"),
        ("(Google Play et App Store)", "(App Store ; Google Play bientôt)"),
        ("(Google Play and App Store)", "(App Store; Google Play coming soon)"),
        # Partie 3 (FAQ « Installer ») :
        ("dans Google Play ou dans l'App Store", "dans l'App Store (bientôt dans Google Play)"),
        ("dans Google Play ou dans l&#x27;App Store", "dans l&#x27;App Store (bientôt dans Google Play)"),
        ("dans Google Play ou dans l’App Store", "dans l’App Store (bientôt dans Google Play)"),
        ("on Google Play or the App Store", "on the App Store (Google Play coming soon)"),
        # Partie 10 de la bascule (EN ATTENTE du oui de Nancy, 22/12) : la phrase des appareils.
        ("iPhone, iPad et Android", "iPhone et iPad (bientôt sur Android)"),
        ("iPhone, iPad and Android", "iPhone and iPad (coming soon on Android)"),
        # Audit du 22/12 (I1) : la FAQ des soins infirmiers FR (visible + JSON-LD) disait l'app offerte sur Android.
        ("CliniQ Pro est offerte sur Android et sur iPhone ou iPad,", "CliniQ Pro est offerte sur iPhone et iPad (bientôt sur Android),"),
        # Examen du 22/12 : FAQ de l'accueil « Est-ce que ça marche sur iPhone ? » (partie 10, C11 ; visible + JSON-LD).
        ("CliniQ Pro est offerte sur Android, iPhone et iPad,", "CliniQ Pro est offerte sur iPhone et iPad (bientôt sur Android),"),
        ("CliniQ Pro is available on Android, iPhone and iPad,", "CliniQ Pro is available on iPhone and iPad (coming soon on Android),"),
    ]
    CARTE = {('fr', 'Android'): "Android · bientôt sur", ('en', 'Android'): "Android · coming soon on"}

ancre = re.compile(r'\n?<a href="' + ABSENT_URL + r'[^"]*" rel="noopener" style="([^"]*)">(.*?)</a>', re.S)

def remplacer_ancre(m, langue):
    style, interieur = m.group(1), m.group(2)
    if 'border-radius: 999px' in style:          # gros bouton du haut de l'accueil : retiré
        compte['bouton_haut'] += 1
        return ''
    if 'flex-direction: column' in style:         # carte : redevient « bientôt », sans lien
        compte['carte'] += 1
        style = style.replace('text-decoration: none; ', '')
        def libelle(mm):
            for (lg, debut), neuf in CARTE.items():
                if lg == langue and mm.group(1).startswith(debut):
                    return mm.group(0).replace(mm.group(1), neuf)
            erreurs.append(f'libellé de carte inconnu : {mm.group(1)}')
            return mm.group(0)
        interieur = re.sub(r'<span style="font-size: 14px; opacity: \.85">([^<]*)</span>', libelle, interieur, count=1)
        return ('\n' if m.group(0).startswith('\n') else '') + f'<span style="{style}">{interieur}</span>'
    erreurs.append(f'lien de la boutique absente de forme inconnue : {m.group(0)[:90]}')
    return m.group(0)

for f in fichiers:
    if not os.path.exists(f):
        continue
    s = open(f, encoding='utf-8').read()
    langue = 'en' if f.startswith('en/') else 'fr'
    s2 = ancre.sub(lambda m: remplacer_ancre(m, langue), s)
    for avant, apres in PHRASES:
        n = s2.count(avant)
        if n:
            s2 = s2.replace(avant, apres)
            compte['phrase'] += n
    if re.search(ABSENT_URL, s2):
        erreurs.append(f'{f} : un lien vers la boutique ABSENTE reste')
    TEXTES[f] = s2

# Ce qui nomme encore les deux plateformes sans lien : à relire à la main (pas une erreur).
a_relire = []
for f in fichiers:
    if f in TEXTES:
        for l in TEXTES[f].splitlines():
            if re.search(r'Android (et|and) iPhone', l) and len(a_relire) < 12:
                a_relire.append(f'{f} : {l.strip()[:110]}')

# 22/12 : en Android seul, plus aucune phrase ne doit promettre l'abonnement dans l'app iPhone AUJOURD'HUI.
if EN_LIGNE == 'android':
    for f in fichiers:
        if f in TEXTES:
            t = TEXTES[f]
            if re.search(r'(vous pouvez aussi vous abonner dans l(\'|&#x27;|’)application|you can also subscribe in the app)', t, re.I):
                erreurs.append(f"{f} : une phrase promet encore l'abonnement dans l'app iPhone")
# Partie 10 : la phrase des appareils ne doit plus nommer la boutique absente comme si l'app y était ; en Android
# seul, plus de précision « sur iPhone et iPad » dans la FAQ « fin de l'essai ».
for f in fichiers:
    if f in TEXTES:
        t = TEXTES[f]
        if 'iPhone, iPad et Android' in t or 'iPhone, iPad and Android' in t:
            erreurs.append(f'{f} : la phrase des appareils nomme encore les trois')
        if EN_LIGNE == 'android' and re.search(r'ce compte à rebours ne s|ce message commence par «\u00a0Création désactivée|this countdown isn|the message reads “Creating', t):
            erreurs.append(f"{f} : une précision « sur iPhone et iPad » reste dans la FAQ « fin de l'essai »")
        # 22/12 : plus aucune phrase qui dit l'app offerte ou disponible sur iPhone ou iPad, au présent (examen du 22/12 :
        # aussi « iPhone et iPad » ; « ( » arrête la recherche, pour ne pas viser « … (bientôt sur iPhone et iPad) »).
        if EN_LIGNE == 'android' and (re.search(r'(offerte?s?|disponibles?) sur [^.<"]{0,40}iPhone ou iPad|(available|offered) on [^.<"]{0,40}iPhone or iPad', t)
                                     or re.search(r'(offerte?s?|disponibles?) sur [^.<"(]{0,40}iPhone et iPad|(available|offered) on [^.<"(]{0,40}iPhone and iPad', t)):
            erreurs.append(f'{f} : une phrase dit encore l\'app offerte sur iPhone ou iPad')
        if EN_LIGNE == 'ios' and re.search(r'(offerte?s?|disponibles?) sur Android|(available|offered) on Android', t):
            erreurs.append(f"{f} : une phrase dit encore l'app offerte sur Android")
        # Examen du 22/12 : la FAQ de l'accueil (partie 10, C11) ne doit jamais rester telle quelle en une boutique.
        if 'offerte sur Android, iPhone et iPad' in t or 'available on Android, iPhone and iPad' in t:
            erreurs.append(f"{f} : la FAQ « ça marche sur iPhone ? » nomme encore les deux boutiques")
print('Variante une boutique :', EN_LIGNE, 'en ligne ;', compte)
if a_relire:
    print('À RELIRE (nomment encore les deux plateformes, sans lien) :'); print('\n'.join(a_relire))
if erreurs:
    print('ARRÊT — à vérifier :'); print('\n'.join(erreurs)); print(REMETTRE); sys.exit(1)
for f, t in TEXTES.items():
    if t != open(f, encoding='utf-8').read():
        open(f, 'w', encoding='utf-8').write(t)
print('OK')
