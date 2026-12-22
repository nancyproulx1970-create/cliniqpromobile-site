#!/usr/bin/env python3
# Bascule du site au lancement (1er janvier 2027). Préparé le 9/12/2026,
# à publier le 31/12 au soir seulement, après : Google Play en production,
# App Store approuvé, et accord de Nancy sur les images.
# Chaque remplacement doit trouver EXACTEMENT le nombre attendu, sinon arrêt.
import glob, re, sys, os
REMETTRE = ('Des fichiers ont pu être écrits. AVANT de relancer, remettre le site sans rien perdre : '
            "git status (regarder), puis git stash push -u -- . ':(exclude)outils' "
            '(tout est mis de côté SAUF les scripts, récupérable par git stash pop).')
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
          "<h2>Essayez CliniQ Pro gratuitement</h2><p>Voyez l'application écran par écran, puis installez-la&nbsp;: 14 jours d'essai gratuit, sans carte de crédit.</p>", 56)
remplacer(FR, '<a class="btn" href="inscription.html" style="background:#FFFFFF;color:#15302F">Réservez votre place</a>',
          '<a class="btn" href="index.html#telecharger" style="background:#FFFFFF;color:#15302F">Installer l\'application</a>', 56)
remplacer(FR, '<p style="font-weight:700">Inscrivez-vous avant le 1er janvier&nbsp;: essai gratuit de 14 jours + 10&nbsp;$ de rabais sur votre premier paiement.</p>', '', 56)
remplacer(EN, "<h2>Launching January 1, 2027</h2><p>See the app screen by screen, then reserve your spot: we'll write to you as soon as it opens.</p>",
          "<h2>Try CliniQ Pro for free</h2><p>See the app screen by screen, then install it: 14-day free trial, no credit card.</p>", 57)
remplacer(EN, '<a class="btn" href="sign-up.html" style="background:#FFFFFF;color:#15302F">Reserve your spot</a>',
          '<a class="btn" href="index.html#telecharger" style="background:#FFFFFF;color:#15302F">Install the app</a>', 57)
remplacer(EN, '<p style="font-weight:700">Sign up before January 1: 14-day free trial + $10 off your first payment.</p>', '', 57)

# 2. Descriptions (moteurs de recherche)
remplacer(FR, 'Essai gratuit de 14 jours + 10 $ de rabais en vous inscrivant avant le 1er janvier.', 'Essai gratuit de 14 jours, sans carte de crédit.')
remplacer(FR, 'Essai gratuit de 14 jours + 10 $ de rabais avant le 1er janvier.', 'Essai gratuit de 14 jours, sans carte de crédit.')
remplacer(EN, '14-day free trial + $10 off when you sign up before January 1.', '14-day free trial, no credit card.')

# 3. Textes datés
# (20/12 : « durées de conservation … avant le lancement » déjà corrigé dans main, retiré d'ici.)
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
    print('ARRÊT — à vérifier :'); print('\n'.join(erreurs)); print(REMETTRE); sys.exit(1)
print('OK')

# 5. Pages d'inscription d'avant le lancement → renvoient aux boutiques (accueil)
REDIR = '''<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex">
<title>CliniQ Pro</title>
<meta http-equiv="refresh" content="0; url={cible}">
<link rel="canonical" href="https://www.cliniqpromobile.ca/{canon}">
</head>
<body style="font-family:system-ui,sans-serif;padding:32px">
<p>{texte} <a href="{cible}">{lien}</a></p>
</body>
</html>
'''
open('inscription.html', 'w', encoding='utf-8').write(REDIR.format(lang='fr-CA', cible='index.html#telecharger', canon='',
    texte="CliniQ Pro est offerte dans Google Play et l'App Store.", lien="Installer l'application"))
open('en/sign-up.html', 'w', encoding='utf-8').write(REDIR.format(lang='en-CA', cible='index.html#telecharger', canon='en/',
    texte='CliniQ Pro is available on Google Play and the App Store.', lien='Install the app'))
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

if erreurs:
    print('ARRÊT (partie 2) — à vérifier :'); print('\n'.join(erreurs)); print(REMETTRE); sys.exit(1)
print('OK (partie 2)')

# ---------------------------------------------------------------------------
# Partie 3 (ajoutée le 20/12/2026, revue du site) : ce que les parties 1 et 2
# laissaient au passé : la réponse « Comment installer » de la FAQ en entier,
# l'en-tête des deux pages de téléchargement, et leur FAQPage sans texte visible.
import json
erreurs = []
INST_FR = ("Cherchez CliniQ Pro dans Google Play ou dans l'App Store pour l'installer ; les mises à jour "
           "arrivent ensuite par la boutique. Il faut Android 11 ou plus récent, ou iOS 15.5 ou plus récent.")
INST_EN = ("Search for CliniQ Pro on Google Play or the App Store to install it; updates then come through "
           "the store. It requires Android 11 or newer, or iOS 15.5 or newer.")
remplacer(['faq.html'], r"Pendant l'avant-première, .*?iOS 15\.5 ou plus récent\.", INST_FR, 1, regex=True)
remplacer(['faq.html'], r"Pendant l&#x27;avant-première, .*?iOS 15\.5 ou plus récent\.", INST_FR.replace("'", "&#x27;"), 1, regex=True)
remplacer(['en/faq.html'], r"During the early access, .*?iOS 15\.5 or newer\.", INST_EN, 2, regex=True)
remplacer(['telecharger.html'], 'Offerte partout au Canada le 1er janvier 2027, avec', 'Offerte partout au Canada, avec', 2)
remplacer(['en/download.html'], 'Available across Canada on January 1, 2027, with', 'Available across Canada, with', 2)
for fichier in ('telecharger.html', 'en/download.html'):
    s = open(fichier, encoding='utf-8').read()
    m = re.search(r'(<script type="application/ld\+json">)(.*?)(</script>)', s, re.S)
    try:
        bloc = json.loads(m.group(2))
        garde = [b for b in bloc if b.get('@type') != 'FAQPage'] if isinstance(bloc, list) else bloc
        if not isinstance(bloc, list) or len(garde) != len(bloc) - 1:
            raise ValueError('FAQPage introuvable')
        s = s[:m.start(2)] + json.dumps(garde, ensure_ascii=False, separators=(',', ':')) + s[m.end(2):]
        open(fichier, 'w', encoding='utf-8').write(s)
    except Exception as e:
        erreurs.append(f'{fichier} : JSON-LD {e}')
for fichier in ('faq.html', 'en/faq.html', 'telecharger.html', 'en/download.html'):
    for b in re.findall(r'<script type="application/ld\+json">(.*?)</script>', open(fichier, encoding='utf-8').read(), re.S):
        try: json.loads(b)
        except Exception as e: erreurs.append(f'{fichier} : JSON-LD invalide après la partie 3 ({e})')
if erreurs:
    print('ARRÊT (partie 3) — à vérifier :'); print('\n'.join(erreurs)); print(REMETTRE); sys.exit(1)
print('OK (partie 3)')

# ---------------------------------------------------------------- partie 4 (22/12/2026)
# Bouton du haut « Essai gratuit » (au lieu de « Nous joindre »), et un bouton d'installation sur
# les pages Tarifs et FAQ, qui n'en avaient aucun. Les pages légales gardent « Nous joindre ».
erreurs = []
# Audit du 22/12 : la page vue après la confirmation du compte (non indexée) garde « Nous joindre », en FR comme en EN.
LEGAL = {'conditions.html', 'confidentialite.html', 'fermeture-compte.html', 'en/terms.html', 'en/privacy.html', 'en/close-account.html',
         'compte-confirme.html', 'en/account-confirmed.html'}
def _bouton(fichiers, avant, apres, mail):
    n = 0
    for f in fichiers:
        if f.replace('\\', '/') in LEGAL: continue
        s = open(f, encoding='utf-8').read()
        if s.count(avant) == 0: continue
        if s.count(avant) != 1: erreurs.append(f'{f} : {s.count(avant)} boutons du haut'); continue
        s = s.replace(avant, apres)
        if f'mailto:{mail}' not in s: continue   # aucune autre adresse sur la page : elle garde « Nous joindre »
        open(f, 'w', encoding='utf-8').write(s); n += 1
    return n
nfr = _bouton(FR, '<a class="btn" href="mailto:soutien@cliniqpromobile.ca">Nous joindre</a>', '<a class="btn" href="index.html#telecharger">Essai gratuit</a>', 'soutien@cliniqpromobile.ca')
nen = _bouton(EN, '<a class="btn" href="mailto:support@cliniqpromobile.ca">Contact us</a>', '<a class="btn" href="index.html#telecharger">Free trial</a>', 'support@cliniqpromobile.ca')
# Audit du 22/12 : comptes EXACTS (une page oubliée ou ajoutée arrête le script).
if (nfr, nen) != (59, 60): erreurs.append(f'boutons du haut : {nfr} FR, {nen} EN (59 FR et 60 EN attendus)')
P = '<p style="margin:20px 0 24px"><a class="btn" style="font-size:18px;padding:15px 26px" href="index.html#telecharger">%s</a></p>\n'
for f, ancre, texte in (('tarifs.html', '<p class="note">Les taxes s\'ajoutent selon votre province.', 'Essayer gratuitement 14 jours'),
                        ('en/pricing.html', '<p class="note">Sales tax is added based on your province', 'Try it free for 14 days'),
                        ('faq.html', '<ul class="sujets">', 'Essayer gratuitement 14 jours'),
                        ('en/faq.html', '<ul class="sujets">', 'Try it free for 14 days')):
    s = open(f, encoding='utf-8').read()
    if s.count(ancre) != 1: erreurs.append(f'{f} : repère du bouton trouvé {s.count(ancre)} fois'); continue
    open(f, 'w', encoding='utf-8').write(s.replace(ancre, P % texte + ancre))
if erreurs:
    print('ARRÊT (partie 4) — à vérifier :'); print('\n'.join(erreurs))
    print(REMETTRE); sys.exit(1)
print(f'OK (partie 4) : {nfr} FR, {nen} EN')

# ---------------------------------------------------------------- partie 5 (22/12/2026)
# Compteur anonyme des clics vers Google Play et l'App Store (même table visites_site, page « /clic/… »).
# Aucun témoin, aucune adresse IP : la provenance voyage déjà dans l'adresse (« via »).
# Audit du 22/12 : la provenance est filtrée (lettres, chiffres, . _ - ; 40 au plus ; sinon « autre » : pas de
# courriel ni d'espace), rangée comme le compteur de visites (youtu.be → youtube…), et SEULE une valeur d'une liste
# fermée (google, bing, youtube, facebook, instagram, linkedin, chatgpt, site, direct) est transmise à Google Play.
erreurs = []
TOUT = FR + EN
def _exact(fichiers, avant, apres, mini):
    n = 0
    for f in fichiers:
        s = open(f, encoding='utf-8').read()
        k = s.count(avant)
        if k == 0: continue
        if k != 1: erreurs.append(f'{f} : {k} fois « {avant[:50]} »'); continue
        open(f, 'w', encoding='utf-8').write(s.replace(avant, apres)); n += 1
    if n != mini: erreurs.append(f'{n} pages au lieu de {mini} exactement : {avant[:60]}')
    return n
# a) La provenance (google, facebook…) suit la personne d'une page à l'autre, comme les campagnes.
nvia = _exact(TOUT, "var p=q.get('utm_source')||q.get('src')||q.get('via');",
              "var p=q.get('utm_source')||q.get('src')||q.get('via')||(h&&s!=='interne'?s:'');", 134)
# b) La phrase de confidentialité dit la vérité sur les clics.
_exact(FR, 'Il compte les visites de façon anonyme, sans adresse IP ni identifiant.',
       'Il compte les visites et les clics vers les boutiques de façon anonyme, sans adresse IP ni identifiant.', 66)
_exact(EN, 'It counts visits anonymously, with no IP address or identifier.',
       'It counts visits and clicks to the app stores anonymously, with no IP address or identifier.', 67)
# c) Le compteur, sur les pages qui ont un bouton de boutique seulement.
CLIC = """<script>/* Compteur de clics vers les boutiques : anonyme, aucun témoin, aucun identifiant. */
(function(){if(navigator.webdriver)return;document.addEventListener('click',function(e){try{var a=e.target.closest&&e.target.closest('a[href]');if(!a)return;var u=new URL(a.href),b=u.hostname==='play.google.com'?'google-play':u.hostname==='apps.apple.com'?'app-store':'';if(!b)return;
var q=new URLSearchParams(location.search),r=document.referrer?new URL(document.referrer):null,h=r?r.hostname.replace(/^www\\./,''):'',ici=location.hostname.replace(/^www\\./,''),cl=function(x){return /google\\./.test(x)?'google':/bing\\./.test(x)?'bing':/youtube\\.|youtu\\.be/.test(x)?'youtube':/facebook\\.|fb\\.|messenger\\./.test(x)?'facebook':/instagram\\./.test(x)?'instagram':/linkedin\\.|lnkd\\./.test(x)?'linkedin':/chatgpt\\.|openai\\./.test(x)?'chatgpt':x;},o=q.get('utm_source')||q.get('src')||q.get('via')||(!h?'direct':h===ici?'site':cl(h)),d=h===ici&&r.pathname!==location.pathname?' > '+r.pathname:'';
o=String(o).toLowerCase();if(!/^[a-z0-9][a-z0-9._-]{0,39}$/.test(o))o='autre';
var g=/^(google|bing|youtube|facebook|instagram|linkedin|chatgpt|site|direct|interne)$/.test(o)?o:'autre';
if(b==='google-play'){u.searchParams.set('referrer','utm_source='+g+'&utm_medium=site');a.href=u.toString();}
fetch('https://anzgkxmxkcetzbtjttuh.supabase.co/rest/v1/visites_site',{method:'POST',keepalive:true,headers:{'apikey':'sb_publishable_18AM9kOIPqqjI1CZz9gqow_Z89LAGnW','Content-Type':'application/json','Prefer':'return=minimal'},body:JSON.stringify({page:'/clic/'+b,source:(o+d).slice(0,100),langue:location.pathname.indexOf('/en/')===0?'en':'fr',appareil:(/Mobi|Android|iPhone|iPad/i.test(navigator.userAgent)||matchMedia('(max-width: 820px)').matches)?'mobile':'ordinateur'})}).catch(function(){});}catch(x){}},true);})();</script>
"""
nclic = 0
for f in TOUT:
    s = open(f, encoding='utf-8').read()
    if not re.search(r'href="https://(play\.google|apps\.apple)\.com/', s): continue
    if s.count('</body>') != 1: erreurs.append(f'{f} : </body> trouvé {s.count("</body>")} fois'); continue
    open(f, 'w', encoding='utf-8').write(s.replace('</body>', CLIC + '</body>')); nclic += 1
if nclic != 4: erreurs.append(f'{nclic} pages avec un bouton de boutique au lieu de 4')
if erreurs:
    print('ARRÊT (partie 5) — à vérifier :'); print('\n'.join(erreurs))
    print(REMETTRE); sys.exit(1)
print(f'OK (partie 5) : {nclic} pages comptent les clics, provenance suivie sur {nvia} pages')

# ---------------------------------------------------------------- partie 6 (22/12/2026)
# Politique de confidentialité : le compteur de clics de la partie 5. Texte APPROUVÉ PAR NANCY le
# 22/12 (recopié mot pour mot), vrai à partir du 1er janvier seulement. Ajouté après la phrase sur les
# données anonymisées du site, et la date de la politique passe au 1er janvier 2027. L'entrée « Ce qui a changé le
# 1er janvier 2027 » (texte approuvé le 22/12) va AU-DESSUS de celle du 10 décembre, qui reste (elle est datée).
erreurs = []
POLITIQUE = (
    ('confidentialite.html',
     'origine de la visite, langue, type d’appareil sans adresse IP et identifiant.</p></li>',
     'origine de la visite, langue, type d’appareil sans adresse IP et identifiant. '
     'Lorsque Vous cliquez sur le lien vers Google Play ou l\'App Store, nous comptons ce clic de façon anonyme. '
     'Pour Google Play, nous transmettons aussi à Google la source générale de Votre visite '
     '(par exemple « facebook » ou « google »), sans nom, courriel ni identifiant.</p></li>',
     '<p><em>Dernière mise à jour : 10 décembre 2026</em></p>\n<h2 class="disp" id="ce-qui-a-change">Ce qui a changé le 10 décembre 2026</h2>',
     '<p><em>Dernière mise à jour : 1er janvier 2027</em></p>\n'
     '<h2 class="disp" id="ce-qui-a-change-2027">Ce qui a changé le 1er janvier 2027</h2>\n'
     '<p>Le site compte maintenant, de façon anonyme, les clics vers Google Play et l\'App Store. '
     'Pour Google Play, la source générale de la visite est aussi transmise à Google, sans nom, courriel ni identifiant. '
     'Le reste de la politique est inchangé.</p>\n'
     '<h2 class="disp" id="ce-qui-a-change">Ce qui a changé le 10 décembre 2026</h2>'),
    ('en/privacy.html',
     'language and type of device, without IP address or identifier.</p></li>',
     'language and type of device, without IP address or identifier. '
     'When You click the link to Google Play or the App Store, we count that click anonymously. '
     'For Google Play, we also send Google the general source of Your visit '
     '(for example, "facebook" or "google"), with no name, email or identifier.</p></li>',
     '<p><em>Last updated: December 10, 2026</em></p>\n<h2 id="what-changed">What changed on December 10, 2026</h2>',
     '<p><em>Last updated: January 1, 2027</em></p>\n'
     '<h2 id="what-changed-2027">What changed on January 1, 2027</h2>\n'
     '<p>The website now counts clicks to Google Play and the App Store anonymously. '
     'For Google Play, the general source of the visit is also sent to Google, with no name, email or identifier. '
     'The rest of this policy is unchanged.</p>\n'
     '<h2 id="what-changed">What changed on December 10, 2026</h2>'),
)
for f, avant, apres, date_avant, date_apres in POLITIQUE:
    s = open(f, encoding='utf-8').read()
    if s.count(avant) != 1: erreurs.append(f'{f} : phrase des données anonymisées trouvée {s.count(avant)} fois (1 attendue)')
    if s.count(date_avant) != 1: erreurs.append(f'{f} : date de la politique trouvée {s.count(date_avant)} fois (1 attendue)')
    if erreurs: continue
    open(f, 'w', encoding='utf-8').write(s.replace(avant, apres).replace(date_avant, date_apres))
if erreurs:
    print('ARRÊT (partie 6) — à vérifier :'); print('\n'.join(erreurs))
    print(REMETTRE); sys.exit(1)
print('OK (partie 6) : politique de confidentialité, FR et EN (compteur de clics, entrée du 1er janvier 2027, date)')

# ---------------------------------------------------------------- partie 7 (22/12/2026)
# Page d'abonnement : sous « Il vous reste X jours d'essai gratuit… », seulement quand l'essai est en cours
# (même condition que ce message), une phrase approuvée par Nancy le 22/12 : l'abonnement commence au paiement.
erreurs = []
for f, phrase in (('abonnement.html', "Votre abonnement commence dès le paiement, même s'il vous reste des jours d'essai."),
                  ('en/subscribe.html', 'Your subscription starts as soon as you pay, even if you still have trial days left.')):
    s = open(f, encoding='utf-8').read()
    p_avant = '<p id="msg-essai" class="avis" hidden></p>'
    js_avant = "$('msg-essai').textContent = T.essai(etat.jours_restants || 0); $('msg-essai').hidden = false; }"
    if s.count(p_avant) != 1: erreurs.append(f'{f} : paragraphe msg-essai trouvé {s.count(p_avant)} fois'); continue
    if s.count(js_avant) != 1: erreurs.append(f'{f} : affichage de msg-essai trouvé {s.count(js_avant)} fois'); continue
    s = s.replace(p_avant, p_avant + '\n<p id="msg-essai-paiement" class="petit" hidden>' + phrase + '</p>')
    s = s.replace(js_avant, js_avant[:-1] + "$('msg-essai-paiement').hidden = false; }")
    open(f, 'w', encoding='utf-8').write(s)
if erreurs:
    print('ARRÊT (partie 7) — à vérifier :'); print('\n'.join(erreurs))
    print(REMETTRE); sys.exit(1)
print('OK (partie 7) : page d\'abonnement, FR et EN (l\'abonnement commence au paiement)')

# ---------------------------------------------------------------- partie 8 (22/12/2026)
# Textes NOUVEAUX : EN ATTENTE du oui de Nancy (22/12). Trois blocs :
#   A. guide « Bien démarrer » (repris du commit 3ca4e8d de guide-corrections, plus « Log in » / « Sign up ») ;
#   B. noms de boutons du site contre l'app 458 (docs/audit/NOMS_DE_BOUTONS_SITE_ET_AIDE_2026-12-22.md
#      du dépôt de l'app, lignes « sûr », chaque libellé revérifié dans lib/ de la 458) ;
#   C. trois constats du parcours d'une nouvelle personne (90 jours, comment s'abonner, essai terminé).
# Tout se fait EN MÉMOIRE : si un seul compte n'est pas exact, rien n'est écrit. La FAQ a deux copies
# d'une réponse : le texte visible (apostrophes &#x27;) et le JSON-LD (apostrophes droites) ; _faq()
# vise chacune avec son propre compte.
erreurs = []
TEXTES = {}
def _lire(f):
    if f not in TEXTES: TEXTES[f] = open(f, encoding='utf-8').read()
    return TEXTES[f]
def _r(f, avant, apres, attendu):
    s = _lire(f); k = s.count(avant)
    if k != attendu: erreurs.append(f'{f} : {k} au lieu de {attendu} : {avant[:70]}'); return
    TEXTES[f] = s.replace(avant, apres)
_LD = re.compile(r'(<script type="application/ld\+json">.*?</script>)', re.S)
def _faq(f, avant, apres, vis=1, ld=1, apres_vis=None):
    """Copie JSON-LD : avant -> apres. Copie visible : mêmes textes, apostrophes en &#x27; (ou apres_vis)."""
    morceaux = _LD.split(_lire(f)); kv = kl = 0
    av = avant.replace("'", '&#x27;')
    ap = apres_vis if apres_vis is not None else apres.replace("'", '&#x27;')
    for i, m in enumerate(morceaux):
        if i % 2: kl += m.count(avant); morceaux[i] = m.replace(avant, apres)
        else: kv += m.count(av); morceaux[i] = m.replace(av, ap)
    if (kv, kl) != (vis, ld): erreurs.append(f'{f} : {kv} visible(s) et {kl} JSON-LD au lieu de {vis} et {ld} : {avant[:60]}'); return
    TEXTES[f] = ''.join(morceaux)
NB = '\u00a0'

# A. Guide « Bien démarrer » (commit 3ca4e8d) : la case s'appelle « À domicile » dans l'app 458
#    (reglage_lieu_pratique.dart), les étapes 1 et 2 d'abord. En anglais, l'onglet et le bouton de
#    connexion s'appellent « Log in » et l'onglet d'inscription « Sign up » (corrections_traductions.dart,
#    clés fswhrumt, mu4eia08, kf94x9wb de connexion_v2).
_r('bien-demarrer.html', 'Vous pouvez toujours toucher « Plus tard / Suivant » et y revenir.',
   "Faites d'abord les étapes 1 et 2. Aux étapes 3 à 6, vous pouvez toucher « Plus tard / Suivant » et y revenir.", 1)
_r('bien-demarrer.html', 'Cochez « Chez le patient »', 'Cochez « À domicile »', 2)
_r('en/getting-started.html', 'You can always tap "Later / Next" and come back to it.',
   'Complete steps 1 and 2 first. At steps 3 to 6, you can tap "Later / Next" and come back to it.', 1)
_r('en/getting-started.html', 'Check "At the patient\'s home"', 'Check "At home"', 2)
_r('en/getting-started.html', 'on the "Registration" tab,', 'on the "Sign up" tab,', 1)
_r('en/getting-started.html', 'go back to the app and tap "Login".', 'go back to the app and tap "Log in".', 1)

# (fin de la partie 8 : vérification du JSON-LD et écriture)
for f, s in TEXTES.items():
    for b in _LD.findall(s):
        try: json.loads(b[len('<script type="application/ld+json">'):-len('</script>')])
        except Exception as e: erreurs.append(f'{f} : JSON-LD invalide après la partie 8 ({e})')
if erreurs:
    print('ARRÊT (partie 8) — rien n\'a été écrit par la partie 8 ; à vérifier :'); print('\n'.join(erreurs))
    print(REMETTRE); sys.exit(1)
for f, s in TEXTES.items():
    open(f, 'w', encoding='utf-8').write(s)
print(f'OK (partie 8) : {len(TEXTES)} pages (guide, noms de boutons, parcours d\'une nouvelle personne) — EN ATTENTE du oui de Nancy')
