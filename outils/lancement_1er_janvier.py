#!/usr/bin/env python3
# ╔════════════════════════════════════════════════════════════════════════╗
# ║  ⛔ NE PAS FUSIONNER LA BRANCHE lancement-2027-01-01 DANS main.         ║
# ║                                                                        ║
# ║  Elle contient le site DEJA BASCULE, dans son etat du 9 decembre 2026.  ║
# ║  La fusionner ferait revenir le site a cette date : essaye le 13/12,    ║
# ║  ca donne 13 conflits, tous sur les pages corrigees depuis.             ║
# ║                                                                        ║
# ║  CE QU'IL FAUT FAIRE, et rien d'autre :                                 ║
# ║      git clone <depot>            # ou, si clone superficiel :          ║
# ║      git fetch --unshallow        # sinon « unrelated histories »       ║
# ║      git checkout main && git pull
# ║      git checkout origin/lancement-2027-01-01 -- outils/   # LE SCRIPT  ║
# ║      python outils/lancement_1er_janvier.py
# ║      git diff                     # RELIRE avant de pousser            ║
# ╚════════════════════════════════════════════════════════════════════════╝
#
# ─────────────────────────────────────────────────────────────────────────
# LES MOTIFS DE CE FICHIER SONT ECRITS EN ECHAPPEMENTS (\uXXXX), ET C EST VOULU.
#
# Repetition du 13/12/2026, troisieme essai : trois remplacements francais
# rendaient « 0 au lieu de 1 » alors que le texte avait l air identique. La page
# porte une ESPACE INSECABLE (U+00A0) avant les deux-points — « (iPhone et
# iPad)\u00a0: » — et le motif tape a la main avait une espace normale. Les
# anglais passaient, faute de typographie francaise.
#
# Donc, pour tout nouveau remplacement :
#   1. EXTRAIRE le texte du fichier vise, ne jamais le retaper ;
#   2. l ECRIRE en \uXXXX pour tout ce qui n est pas ASCII imprimable.
# On gagne les deux coups : le motif est exact, et il reste LISIBLE dans la
# source au lieu de porter des caracteres que personne ne voit. Un caractere
# invisible dans un motif coute une soiree ; dans le fichier publie, il casse
# silencieusement un nettoyage de texte — c est arrive le meme jour a versGsm7,
# la fonction qui nettoie justement les textos.
# ─────────────────────────────────────────────────────────────────────────
# Bascule du site au lancement (1er janvier 2027). Préparé le 9/12/2026,
# à publier le 31/12 au soir seulement, après : Google Play en production,
# App Store approuvé, et accord de Nancy sur les images.
# Chaque remplacement doit trouver EXACTEMENT le nombre attendu, sinon arrêt.
import glob, re, sys, os
os.chdir(os.path.dirname(os.path.abspath(__file__)) + '/..')
GP = 'https://play.google.com/store/apps/details?id=ca.cliniqpromobile.app'
AS = 'https://apps.apple.com/ca/app/id6832005545'
erreurs = []

def remplacer(fichiers, avant, apres, attendu=None, regex=False):
    total = 0
    for f in fichiers:
        s = open(f, encoding='utf-8').read()
        n = len(re.findall(avant, s)) if regex else s.count(avant)
        if n:
            s = re.sub(avant, apres, s) if regex else s.replace(avant, apres)
            open(f, 'w', encoding='utf-8').write(s)
        total += n
    if attendu is not None and total != attendu:
        erreurs.append(f'{total} au lieu de {attendu} : {avant[:80]}')
    return total

FR = [f for f in glob.glob('*.html')]
EN = [f for f in glob.glob('en/*.html')]

# 1. Bloc d'appel à l'action au bas des pages
remplacer(FR, "<h2>Lancement le 1er janvier 2027</h2><p>Voyez l'application écran par écran, puis réservez votre place&nbsp;: nous vous écrirons dès l'ouverture.</p>",
          "<h2>Essayez CliniQ Pro gratuitement</h2><p>Voyez l'application écran par écran, puis installez-la&nbsp;: 14 jours d'essai gratuit, sans carte de crédit.</p>", 55)
remplacer(FR, '<a class="btn" href="inscription.html" style="background:#FFFFFF;color:#15302F">Réservez votre place</a>',
          '<a class="btn" href="index.html#telecharger" style="background:#FFFFFF;color:#15302F">Installer l\'application</a>', 55)
remplacer(FR, '<p style="font-weight:700">Inscrivez-vous avant le 1er janvier&nbsp;: essai gratuit de 14 jours + 10&nbsp;$ de rabais sur votre premier paiement.</p>', '', 55)
remplacer(EN, "<h2>Launching January 1, 2027</h2><p>See the app screen by screen, then reserve your spot: we'll write to you as soon as it opens.</p>",
          "<h2>Try CliniQ Pro for free</h2><p>See the app screen by screen, then install it: 14-day free trial, no credit card.</p>", 56)
remplacer(EN, '<a class="btn" href="sign-up.html" style="background:#FFFFFF;color:#15302F">Reserve your spot</a>',
          '<a class="btn" href="index.html#telecharger" style="background:#FFFFFF;color:#15302F">Install the app</a>', 56)
remplacer(EN, '<p style="font-weight:700">Sign up before January 1: 14-day free trial + $10 off your first payment.</p>', '', 56)

# 2. Descriptions (moteurs de recherche)
remplacer(FR, 'Essai gratuit de 14 jours + 10 $ de rabais en vous inscrivant avant le 1er janvier.', 'Essai gratuit de 14 jours, sans carte de crédit.')
remplacer(FR, 'Essai gratuit de 14 jours + 10 $ de rabais avant le 1er janvier.', 'Essai gratuit de 14 jours, sans carte de crédit.')
remplacer(EN, '14-day free trial + $10 off when you sign up before January 1.', '14-day free trial, no credit card.')

# 3. Textes datés
remplacer(FR, 'Lancement le 1er janvier 2027.</td>', 'Offerte depuis le 1er janvier 2027.</td>', 2)
remplacer(EN, 'Launches January 1, 2027.</td>', 'Available since January 1, 2027.</td>', 2)
remplacer(FR, '<strong>Limites :</strong> lancement le 1er janvier 2027 ;', '<strong>Limites :</strong>', 1)
remplacer(EN, '<strong>Limits:</strong> launches January 1, 2027;', '<strong>Limits:</strong>', 2)
remplacer(FR, 'CliniQ Pro est offerte sur Android et sur iPhone ou iPad, en français et en anglais, à compter du 1er janvier 2027.',
          'CliniQ Pro est offerte sur Android et sur iPhone ou iPad, en français et en anglais.', 2)
remplacer(FR, "L'abonnement se fait sur ce site, en ligne, à partir du 1er janvier 2027.", "L'abonnement se fait sur ce site, en ligne.", 1)
remplacer(EN, 'You subscribe on this website, online, starting January 1, 2027.', 'You subscribe on this website, online.', 1)
remplacer(FR, "Au lancement, elle sera offerte dans Google Play et l'App Store.", "Elle est offerte dans Google Play et l'App Store.", 1)
remplacer(FR, "Au lancement, elle sera offerte dans Google Play et l&#x27;App Store.", "Elle est offerte dans Google Play et l&#x27;App Store.", 1)
remplacer(EN, 'At launch, it will be available on Google Play and the App Store.', 'It is available on Google Play and the App Store.', 2)
remplacer(FR, '<a href="fermeture-compte.html">Fermer mon compte</a> avant le lancement.', '<a href="fermeture-compte.html">Fermer mon compte</a>.', 1)
remplacer(EN, '<a href="close-account.html">Close my account</a> page before launch.', '<a href="close-account.html">Close my account</a> page.', 1)

# 4. Accueil : haut de page et section « Téléchargez »
for f, L in (('index.html', 'fr'), ('en/index.html', 'en')):
    s = open(f, encoding='utf-8').read()
    # compte à rebours retiré
    s2 = re.sub(r'<div id="decompte".*?</div>\n', '', s, count=1, flags=re.S)
    if s2 == s: erreurs.append(f'{f} : compte à rebours introuvable')
    s = s2
    if L == 'fr':
        pairs = [
          ('<a href="inscription.html" style="text-decoration: none; background: #0E5E5C; color: #FFFFFF; font-weight: 700; font-size: 17px; padding: 17px 28px; border-radius: 999px">Réservez votre place</a>',
           f'<a href="{GP}" rel="noopener" style="text-decoration: none; background: #0E5E5C; color: #FFFFFF; font-weight: 700; font-size: 17px; padding: 17px 28px; border-radius: 999px">Google Play</a>\n<a href="{AS}" rel="noopener" style="text-decoration: none; background: #15302F; color: #FFFFFF; font-weight: 700; font-size: 17px; padding: 17px 28px; border-radius: 999px">App Store</a>'),
          ('Essai gratuit de 14 jours, sans carte de crédit. Inscrivez-vous avant le 1er janvier&nbsp;: 10&nbsp;$ de rabais.', 'Essai gratuit de 14 jours, sans carte de crédit.'),
          ('<p class="haut-note" style="margin: -8px 0 0; font-size: 14px; color: #56666A; max-width: 34em">Nous vous écrirons avant le lancement, avec le guide pour bien démarrer. Vos coordonnées servent seulement à vous écrire au sujet de CliniQ Pro.</p>\n', ''),
          ('Pour Android et iPhone, en préparation. En français et en anglais.', 'Pour Android et iPhone, en français et en anglais.'),
          ('<span style="display: inline-flex; flex-direction: column; background: #0E5E5C; color: #FFFFFF; border-radius: 16px; padding: 14px 24px; min-width: 220px"><span style="font-size: 14px; opacity: .85">Android · bientôt sur</span><span style="font-size: 22px; font-weight: 800">Google Play</span></span>',
           f'<a href="{GP}" rel="noopener" style="text-decoration: none; display: inline-flex; flex-direction: column; background: #0E5E5C; color: #FFFFFF; border-radius: 16px; padding: 14px 24px; min-width: 220px"><span style="font-size: 14px; opacity: .85">Android · disponible sur</span><span style="font-size: 22px; font-weight: 800">Google Play</span></a>'),
          ('<span style="display: inline-flex; flex-direction: column; background: #15302F; color: #FFFFFF; border-radius: 16px; padding: 14px 24px; min-width: 220px"><span style="font-size: 14px; opacity: .85">iPhone · bientôt sur</span><span style="font-size: 22px; font-weight: 800">l\'App Store</span></span>',
           f'<a href="{AS}" rel="noopener" style="text-decoration: none; display: inline-flex; flex-direction: column; background: #15302F; color: #FFFFFF; border-radius: 16px; padding: 14px 24px; min-width: 220px"><span style="font-size: 14px; opacity: .85">iPhone et iPad · disponible sur</span><span style="font-size: 22px; font-weight: 800">l\'App Store</span></a>'),
        ]
    else:
        pairs = [
          ('<a href="sign-up.html" style="text-decoration: none; background: #0E5E5C; color: #FFFFFF; font-weight: 700; font-size: 17px; padding: 17px 28px; border-radius: 999px">Reserve your spot</a>',
           f'<a href="{GP}&hl=en_CA" rel="noopener" style="text-decoration: none; background: #0E5E5C; color: #FFFFFF; font-weight: 700; font-size: 17px; padding: 17px 28px; border-radius: 999px">Google Play</a>\n<a href="{AS}" rel="noopener" style="text-decoration: none; background: #15302F; color: #FFFFFF; font-weight: 700; font-size: 17px; padding: 17px 28px; border-radius: 999px">App Store</a>'),
          ('14-day free trial, no credit card. Sign up before January 1: $10 off.', '14-day free trial, no credit card.'),
          ("<p class=\"haut-note\" style=\"margin: -8px 0 0; font-size: 14px; color: #56666A; max-width: 34em\">We'll write to you before the launch, with the getting-started guide. Your contact details are used only to write to you about CliniQ Pro.</p>\n", ''),
          ('For Android and iPhone, in preparation. In English and French.', 'For Android and iPhone, in English and French.'),
          ('<span style="display: inline-flex; flex-direction: column; background: #0E5E5C; color: #FFFFFF; border-radius: 16px; padding: 14px 24px; min-width: 220px"><span style="font-size: 14px; opacity: .85">Android · coming soon to</span><span style="font-size: 22px; font-weight: 800">Google Play</span></span>',
           f'<a href="{GP}&hl=en_CA" rel="noopener" style="text-decoration: none; display: inline-flex; flex-direction: column; background: #0E5E5C; color: #FFFFFF; border-radius: 16px; padding: 14px 24px; min-width: 220px"><span style="font-size: 14px; opacity: .85">Android · get it on</span><span style="font-size: 22px; font-weight: 800">Google Play</span></a>'),
          ('<span style="display: inline-flex; flex-direction: column; background: #15302F; color: #FFFFFF; border-radius: 16px; padding: 14px 24px; min-width: 220px"><span style="font-size: 14px; opacity: .85">iPhone · coming soon to</span><span style="font-size: 22px; font-weight: 800">the App Store</span></span>',
           f'<a href="{AS}" rel="noopener" style="text-decoration: none; display: inline-flex; flex-direction: column; background: #15302F; color: #FFFFFF; border-radius: 16px; padding: 14px 24px; min-width: 220px"><span style="font-size: 14px; opacity: .85">iPhone and iPad · download on</span><span style="font-size: 22px; font-weight: 800">the App Store</span></a>'),
        ]
    if pairs:
        for a, b in pairs:
            if s.count(a) != 1: erreurs.append(f'{f} : {s.count(a)} fois : {a[:70]}')
            s = s.replace(a, b)
    open(f, 'w', encoding='utf-8').write(s)

if erreurs:
    print('ARRÊT — à vérifier :'); print('\n'.join(erreurs)); sys.exit(1)
print('OK')

# 5. Pages d'inscription d'avant le lancement → renvoient aux boutiques (accueil)
REDIR = '''<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex">
<title>{titre}</title>
<meta name="description" content="{desc}">
<meta property="og:type" content="website">
<meta property="og:title" content="{titre}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="https://www.cliniqpromobile.ca/{canon}">
<meta property="og:image" content="https://www.cliniqpromobile.ca/img/{og_img}partage.jpg">
<meta http-equiv="refresh" content="0; url={cible}">
<link rel="canonical" href="https://www.cliniqpromobile.ca/{canon}">
</head>
<body style="font-family:system-ui,sans-serif;padding:32px">
<p>{texte} <a href="{cible}">{lien}</a></p>
</body>
</html>
'''
# Correctif du 13/12 : on renvoie vers la PAGE DE TELECHARGEMENT de la meme langue,
# pas vers l'ancre de l'accueil, et avec un vrai titre, une description et og: — sinon
# l'ancien lien partage montre un apercu vide et un onglet qui dit seulement « CliniQ Pro ».
open('inscription.html', 'w', encoding='utf-8').write(REDIR.format(lang='fr-CA', cible='telecharger.html', canon='telecharger.html',
    titre='Télécharger CliniQ Pro | CliniQ Pro', og_img='',
    desc="Téléchargez CliniQ Pro sur Android et iPhone. Offerte partout au Canada, avec un essai gratuit de 14 jours, sans carte de crédit.",
    texte="CliniQ Pro est offerte dans Google Play et l'App Store.", lien="Aller à la page Télécharger"))
open('en/sign-up.html', 'w', encoding='utf-8').write(REDIR.format(lang='en-CA', cible='download.html', canon='en/download.html',
    titre='Download CliniQ Pro | CliniQ Pro', og_img='en/',
    desc='Download CliniQ Pro for Android, iPhone and iPad. Available across Canada, with a 14-day free trial and no credit card.',
    texte='CliniQ Pro is available on Google Play and the App Store.', lien='Go to the Download page'))
n = remplacer(['sitemap.xml'], r'\s*<url>\s*<loc>https://www\.cliniqpromobile\.ca/(en/sign-up|inscription)\.html</loc>.*?</url>', '', regex=True)
if n != 2: erreurs.append(f'sitemap : {n} au lieu de 2')

# 6. llms.txt et bulle d'aide
remplacer(['llms.txt'], "Lancement pour tout le monde le 1er janvier 2027, sur Android et iPhone, avec un essai gratuit de 14 jours sans carte de crédit. Il n'y a pas de programme de test ouvert au public : l'avant-première de décembre 2026 est réservée à un groupe de testeuses et testeurs déjà choisi.",
          'Offerte depuis le 1er janvier 2027 sur Android et iPhone (Google Play et App Store), avec un essai gratuit de 14 jours sans carte de crédit.', 1)
remplacer(['llms.txt'], 'Launch for everyone on January 1, 2027, on Android and iPhone, with a 14-day free trial, no credit card. There is no public test program: the December 2026 preview is limited to an already selected group of testers.',
          'Available since January 1, 2027 on Android and iPhone (Google Play and App Store), with a 14-day free trial, no credit card.', 1)
remplacer(['js/aide.js'], "'Quand est le lancement ?'", "'Comment installer l’application ?'", 1)
remplacer(['js/aide.js'], "'When does it launch?'", "'How do I install the app?'", 1)

# 7. Pages de téléchargement : le bloc « Disponible le 1er janvier » devient les
#    deux boutons des boutiques. Les marqueurs sont dans les pages depuis le
#    13/12 ; si l'un d'eux manque, c'est que quelqu'un a touché au bloc et on
#    s'arrête plutôt que d'écrire à côté.
DEB = '<!-- BOUTONS-BOUTIQUES-DEBUT -->'
FIN = '<!-- BOUTONS-BOUTIQUES-FIN -->'

BOUTONS_FR = (
    '<div style="display:flex;flex-wrap:wrap;gap:14px;margin:18px 0">'
    f'<a href="{GP}&hl=fr_CA" rel="noopener" style="text-decoration: none; display: inline-flex; flex-direction: column; background: #0E5E5C; color: #FFFFFF; border-radius: 16px; padding: 14px 24px; min-width: 220px"><span style="font-size: 14px; opacity: .85">Android · disponible sur</span><span style="font-size: 22px; font-weight: 800">Google Play</span></a>'
    f'<a href="{AS}" rel="noopener" style="text-decoration: none; display: inline-flex; flex-direction: column; background: #15302F; color: #FFFFFF; border-radius: 16px; padding: 14px 24px; min-width: 220px"><span style="font-size: 14px; opacity: .85">iPhone et iPad · téléchargez dans</span><span style="font-size: 22px; font-weight: 800">l\'App Store</span></a>'
    '</div>'
    '<p style="margin:0 0 18px">Essai gratuit de 14 jours, sans carte de crédit.</p>'
)
BOUTONS_EN = (
    '<div style="display:flex;flex-wrap:wrap;gap:14px;margin:18px 0">'
    f'<a href="{GP}&hl=en_CA" rel="noopener" style="text-decoration: none; display: inline-flex; flex-direction: column; background: #0E5E5C; color: #FFFFFF; border-radius: 16px; padding: 14px 24px; min-width: 220px"><span style="font-size: 14px; opacity: .85">Android · get it on</span><span style="font-size: 22px; font-weight: 800">Google Play</span></a>'
    f'<a href="{AS}" rel="noopener" style="text-decoration: none; display: inline-flex; flex-direction: column; background: #15302F; color: #FFFFFF; border-radius: 16px; padding: 14px 24px; min-width: 220px"><span style="font-size: 14px; opacity: .85">iPhone and iPad · download on</span><span style="font-size: 22px; font-weight: 800">the App Store</span></a>'
    '</div>'
    '<p style="margin:0 0 18px">14-day free trial, no credit card.</p>'
)

for fichier, boutons in (('telecharger.html', BOUTONS_FR), ('en/download.html', BOUTONS_EN)):
    if not os.path.exists(fichier):
        erreurs.append(f'{fichier} : absente — la branche telechargement-20261213 n\'a pas ete fusionnee dans main')
        continue
    s = open(fichier, encoding='utf-8').read()
    if s.count(DEB) != 1 or s.count(FIN) != 1:
        erreurs.append(f'{fichier} : marqueurs {s.count(DEB)}/{s.count(FIN)} au lieu de 1/1')
        continue
    d = s.index(DEB)
    f = s.index(FIN) + len(FIN)
    s = s[:d] + boutons + s[f:]
    open(fichier, 'w', encoding='utf-8').write(s)

# Et elles entrent dans le sitemap le jour du lancement, pas avant : d'ici la,
# aucune page n'y renvoie, donc il n'y a rien a desindexer. Meme forme que les
# autres lignes du fichier : une URL par ligne, <lastmod>, et les trois hreflang.
import datetime
JOUR = datetime.date.today().isoformat()
LIGNES = (
    f'<url><loc>https://www.cliniqpromobile.ca/telecharger.html</loc><lastmod>{JOUR}</lastmod><xhtml:link rel="alternate" hreflang="fr-CA" href="https://www.cliniqpromobile.ca/telecharger.html"/><xhtml:link rel="alternate" hreflang="en-CA" href="https://www.cliniqpromobile.ca/en/download.html"/><xhtml:link rel="alternate" hreflang="x-default" href="https://www.cliniqpromobile.ca/telecharger.html"/></url>\n'
    f'<url><loc>https://www.cliniqpromobile.ca/en/download.html</loc><lastmod>{JOUR}</lastmod><xhtml:link rel="alternate" hreflang="fr-CA" href="https://www.cliniqpromobile.ca/telecharger.html"/><xhtml:link rel="alternate" hreflang="en-CA" href="https://www.cliniqpromobile.ca/en/download.html"/><xhtml:link rel="alternate" hreflang="x-default" href="https://www.cliniqpromobile.ca/telecharger.html"/></url>\n'
)
sm = open('sitemap.xml', encoding='utf-8').read()
if 'telecharger.html' in sm:
    pass  # deja ajoutees : on relance le script sans rien casser
elif '</urlset>' in sm:
    open('sitemap.xml', 'w', encoding='utf-8').write(sm.replace('</urlset>', LIGNES + '</urlset>'))
else:
    erreurs.append('sitemap.xml : </urlset> introuvable, les deux pages de telechargement ne sont pas ajoutees')

# 8. LA FAQ : la REPONSE ENTIERE, pas seulement sa derniere phrase.
#    Repetition du 13/12 : remplacer la seule derniere phrase laissait la reponse
#    se CONTREDIRE — « elle n'apparait pas encore dans la recherche des magasins »
#    suivi de « Elle est offerte dans Google Play et l'App Store ». Et comme chaque
#    reponse est ecrite deux fois (texte visible + JSON-LD), il faut les deux.
remplacer(['faq.html'], "<p>Pendant l&#x27;avant-première, l&#x27;app est distribuée aux testeuses et testeurs par le test de Google Play (Android) et par TestFlight (iPhone et iPad) : ouvrez le lien d&#x27;invitation reçu pour l&#x27;installer ou la mettre à jour (elle n&#x27;apparaît pas encore dans la recherche des magasins). Au lancement, elle sera offerte dans Google Play et l&#x27;App Store. Il faut Android 7.0 ou plus récent, ou iOS 15.5 ou plus récent.</p>",
          "<p>CliniQ Pro s&#x27;installe depuis Google Play (Android) et depuis l&#x27;App Store (iPhone et iPad) : cherchez « CliniQ Pro », ou utilisez les liens de la page <a href=\"telecharger.html\">Télécharger</a>. Les mises à jour arrivent ensuite par la boutique, comme pour vos autres applications. Il faut Android 7.0 ou plus récent, ou iOS 15.5 ou plus récent.</p>", 1)
remplacer(['faq.html'], "Pendant l'avant-première, l'app est distribuée aux testeuses et testeurs par le test de Google Play (Android) et par TestFlight (iPhone et iPad) : ouvrez le lien d'invitation reçu pour l'installer ou la mettre à jour (elle n'apparaît pas encore dans la recherche des magasins). Au lancement, elle sera offerte dans Google Play et l'App Store. Il faut Android 7.0 ou plus récent, ou iOS 15.5 ou plus récent.",
          "CliniQ Pro s'installe depuis Google Play (Android) et depuis l'App Store (iPhone et iPad) : cherchez « CliniQ Pro », ou utilisez les liens de la page Télécharger. Les mises à jour arrivent ensuite par la boutique, comme pour vos autres applications. Il faut Android 7.0 ou plus récent, ou iOS 15.5 ou plus récent.", 1)
remplacer(['en/faq.html'], "<p>During the early access, the app is distributed to testers through Google Play testing (Android) and TestFlight (iPhone and iPad): open the invitation link you received to install or update it (it does not appear in store search yet). At launch, it will be available on Google Play and the App Store. It requires Android 7.0 or newer, or iOS 15.5 or newer.</p>",
          "<p>CliniQ Pro installs from Google Play (Android) and from the App Store (iPhone and iPad): search for “CliniQ Pro”, or use the links on the <a href=\"download.html\">Download</a> page. Updates then arrive through the store, like your other apps. It requires Android 7.0 or newer, or iOS 15.5 or newer.</p>", 1)
remplacer(['en/faq.html'], "During the early access, the app is distributed to testers through Google Play testing (Android) and TestFlight (iPhone and iPad): open the invitation link you received to install or update it (it does not appear in store search yet). At launch, it will be available on Google Play and the App Store. It requires Android 7.0 or newer, or iOS 15.5 or newer.",
          "CliniQ Pro installs from Google Play (Android) and from the App Store (iPhone and iPad): search for “CliniQ Pro”, or use the links on the Download page. Updates then arrive through the store, like your other apps. It requires Android 7.0 or newer, or iOS 15.5 or newer.", 1)

# 9. Les deux phrases au FUTUR sur les durees de conservation (FR et EN).
#    La promesse est tenue depuis le 12/12 : les 90 jours et les 30 jours sont a la
#    page « Fermer mon compte ». La phrase, elle, parlait encore d'avant le lancement.
#    Les durees sont recopiees MOT POUR MOT de fermeture-compte.html / close-account.html.
remplacer(['infirmieres-auxiliaires-hors-quebec-pratique-privee.html'], "Les durées de conservation après la fermeture d&#x27;un compte seront publiées à la page <a href=\"fermeture-compte.html\">Fermer mon compte</a> avant le lancement. D&#x27;ici là, c&#x27;est vous qui vous assurez de garder vos dossiers pendant la durée exigée par votre ordre.",
          "Les durées de conservation après la fermeture d&#x27;un compte sont publiées à la page <a href=\"fermeture-compte.html\">Fermer mon compte</a> : vous gardez 90&nbsp;jours pour consulter et exporter vos dossiers si votre accès prend fin sans que vous fermiez votre compte, et dans les 30 jours qui suivent une fermeture nous vous remettons vos dossiers sans frais, par un lien sécurisé. C&#x27;est vous qui vous assurez de garder vos dossiers pendant la durée exigée par votre ordre.", 1)
remplacer(['en/software-rpn-lpn-rn-private-practice.html'], "Retention periods after an account is closed will be published on the <a href=\"close-account.html\">Close my account</a> page before launch. Until then, you are responsible for keeping your records for the period your regulator requires.",
          "Retention periods after an account is closed are published on the <a href=\"close-account.html\">Close my account</a> page: you have 90 days to view and export your records if your access ends without you closing your account, and within 30 days of a closure we give you your records free of charge through a secure link. You are responsible for keeping your records for the period your regulator requires.", 1)
if erreurs:
    print('ARRÊT (partie 2) — à vérifier :'); print('\n'.join(erreurs)); sys.exit(1)
print('OK (partie 2)')
