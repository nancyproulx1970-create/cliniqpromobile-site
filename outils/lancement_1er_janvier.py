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
    # 22/12 (répétition de la partie 10) : la page n'est écrite que si TOUS ses repères sont trouvés. Sinon, une
    # relance sur un site déjà basculé en variante « ios » remettait le lien Google Play sur la carte de l'accueil.
    n_err = len(erreurs)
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
    if len(erreurs) == n_err:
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

# B. Noms de boutons : site FR et EN contre l'app 458 (audit du 22/12, lignes « sûr » ; « Centre financier »
#    / “Financial Centre” → « Finances », le nom de la page dans l'app). Chaque libellé est cité du code de la
#    458 (fichier entre parenthèses). Comptes : copie visible + copie JSON-LD de la FAQ.
G, D = '«' + NB, NB + '»'                       # guillemets français de la FAQ (espaces insécables)
def q(t): return G + t + D
# B1. Services : l'interrupteur s'appelle « Je donne encore ce service » (afficher_mes_services.dart).
_faq('faq.html', 'désactivez ' + q('Offert au nouveau rendez-vous'), 'désactivez ' + q('Je donne encore ce service'))
_faq('en/faq.html', 'turn off “Offered when booking”', 'turn off “I still offer this service”')
# B2. Rappel masqué : « Ne plus me le rappeler pour ce rendez-vous » (choses_a_completer.dart), 2 réponses.
_faq('faq.html', q('Ne plus me le rappeler pour cette visite'), q('Ne plus me le rappeler pour ce rendez-vous'), 2, 2)
_faq('en/faq.html', "“Don't remind me again for this visit”", "“Don't remind me again for this appointment”", 2, 2)
# B3. Consentement au 1er appel : « Qui est au téléphone ? », « Le patient » / « Un représentant »
#     (consentements_nouveau_patient.dart).
_faq('faq.html', q('Qui répond' + NB + '?'), q('Qui est au téléphone' + NB + '?'))
_faq('faq.html', 'Touchez ' + q('Un proche'), 'Touchez ' + q('Un représentant'))
_faq('en/faq.html', '“Who is answering?”', '“Who is on the phone?”')
_faq('en/faq.html', 'Tap “A family member”', 'Tap “A representative”')
# B4. Kilomètres : la carte du haut montre « Ce mois-ci » et « Cette année ({année}) » (revue_kilometrage.dart) ;
#     pas d'année écrite en dur (audit du 22/12 : « 2027 » serait faux en 2028).
_faq('faq.html', "La carte du haut montre l'année" + NB + ': vos ' + q("Kilomètres d'affaires depuis le 1er janvier") + '.',
     'La carte du haut montre ' + q('Ce mois-ci') + ' et ' + q('Cette année') + ", avec l'année en cours entre parenthèses.")
_faq('en/faq.html', 'The top card shows the year: your “Business kilometres since January 1”.',
     'The top card shows “This month” and “This year”, with the current year in parentheses.')
# B5. Journée de déplacements : « Ce trajet compte-t-il pour votre travail ? », « Oui, il compte »,
#     « Non, l'enlever » (ouvrir_correction_journee_km.dart).
_faq('faq.html', 'Si un déplacement est ' + q('À préciser') + ', répondez ' + q('Oui, effectué') + ' ou ' + q('Non, aucun déplacement') + '.',
     "Si l'app demande " + q('Ce trajet compte-t-il pour votre travail' + NB + '?') + ', répondez ' + q('Oui, il compte') + ' ou ' + q("Non, l'enlever") + '.')
_faq('en/faq.html', 'If a trip is “To clarify”, answer “Yes, made” or “No, no trip”.',
     'If the app asks “Was this trip for your work?”, answer “Yes, it counts” or “No, remove it”.')
# B6. Rapport de taxes : fréquence « Chaque mois / Chaque trimestre / Une fois par année », « Période de
#     déclaration », « Ventes et autres revenus, avant taxes (ligne 101) » (rapport_taxes_vue.dart) ; les
#     « Revenus encaissés (taxes incluses) » ne sont pas dans ce rapport (ils sont dans « Pour mon comptable »).
_faq('faq.html', 'Choisissez le trimestre (ou ' + q('Année complète') + ") et l'année. Vous voyez les " + q('Revenus encaissés (taxes incluses)') + ', les ' + q('Ventes avant taxes') + ' et',
     'La première fois, indiquez à quelle fréquence vous faites vos déclarations (' + q('Chaque mois') + ', ' + q('Chaque trimestre') + ' ou ' + q('Une fois par année') + "). Choisissez ensuite l'année et, s'il y a lieu, la " + q('Période de déclaration') + '. Vous voyez les ' + q('Ventes et autres revenus, avant taxes (ligne 101)') + ' et')
_faq('en/faq.html', 'Choose the quarter (or “Full year”) and the year. You see the “Income collected (taxes included)”, the “Sales before taxes” and',
     'The first time, tell the app how often you file (“Every month”, “Every quarter” or “Once a year”). Then choose the year and, if needed, the “Reporting period”. You see the “Sales and other revenue, before taxes (line 101)” and')
# B7. Déconnexion : fenêtre « Se déconnecter ? », bouton « Se déconnecter » (accueil_widget.dart).
_faq('faq.html', 'Confirmez avec ' + q('Déconnexion') + ' dans la fenêtre ' + q('Confirmer la déconnexion') + '.',
     'Confirmez avec ' + q('Se déconnecter') + ' dans la fenêtre ' + q('Se déconnecter' + NB + '?') + '.')
_faq('en/faq.html', 'Confirm with “Log out” in the “Confirm logout” window.', 'Confirm with “Sign out” in the “Sign out?” window.')
# B8. Créer un rendez-vous : plus de case « Ajouter au calendrier » (agenda_premium_widget.dart, lot 418) ; une
#     place libre ouvre « Que voulez-vous ajouter? » → « Rendez-vous patient » (bottom_sheet_choix_type_creneau).
_faq('faq.html', 'touchez un créneau libre (' + q('Ajouter au calendrier') + '), puis ' + q('Rendez-vous patient') + '.',
     'touchez un créneau libre, puis, dans ' + q('Que voulez-vous ajouter?') + ', touchez ' + q('Rendez-vous patient') + '.')
_faq('en/faq.html', 'tap a free time slot (“Add to calendar”), then “Patient appointment”.',
     'tap a free time slot, then, in “What would you like to add?”, tap “Patient appointment”.')
# B9. « Insérer mon modèle » et « Changer mon modèle » n'existent plus dans la 458 : la question est
#     retirée (visible ET JSON-LD) ; les sachets : avant de finaliser, « Ajouter la traçabilité ? » →
#     « Ajouter » (editeur_note_clinique.dart).
_faq('faq.html', q('Insérer mon modèle') + ' remplit la ligne ' + q('Traçabilité' + NB + ':') + " avec les codes inscrits à la visite. S'ils manquent, l'app vous demande avant de finaliser",
     "Avant de finaliser, si les codes inscrits à la visite ne sont pas dans la note, l'app vous demande")
_faq('en/faq.html', '“Insert my template” fills the “Traceability:” line with the codes recorded for the visit. If any are missing, before you finalize the app asks',
     'Before you finalize, if the codes recorded for the visit are not in the note, the app asks')
def _retirer_question(f, nom):
    s = _lire(f)
    # copie visible : le <details> entier, et son retour de ligne
    vis = re.compile(r'<details class="q"><summary>' + re.escape(html_ent(nom)) + r'</summary>.*?</details>\n', re.S)
    k = len(vis.findall(s))
    if k != 1: erreurs.append(f'{f} : question « {nom[:50]} » visible {k} fois au lieu de 1'); return
    s = vis.sub('', s)
    # copie JSON-LD : on retire l'élément de mainEntity ; le reste du bloc est réécrit à l'identique
    # (json.dumps rend le même texte, vérifié le 22/12).
    trouve = 0
    def _bloc(m):
        nonlocal trouve
        d = json.loads(m.group(2))
        if not (isinstance(d, dict) and d.get('@type') == 'FAQPage'): return m.group(0)
        if json.dumps(d, ensure_ascii=False) != m.group(2): erreurs.append(f'{f} : JSON-LD pas réécrit à l\'identique'); return m.group(0)
        avant = len(d['mainEntity'])
        d['mainEntity'] = [x for x in d['mainEntity'] if x.get('name') != nom]
        trouve += avant - len(d['mainEntity'])
        return m.group(1) + json.dumps(d, ensure_ascii=False) + m.group(3)
    s = re.sub(r'(<script type="application/ld\+json">)(.*?)(</script>)', _bloc, s, flags=re.S)
    if trouve != 1: erreurs.append(f'{f} : question « {nom[:50]} » JSON-LD {trouve} fois au lieu de 1'); return
    TEXTES[f] = s
def html_ent(t): return t.replace("'", '&#x27;')
_retirer_question('faq.html', 'À quoi sert ' + q('Insérer mon modèle') + NB + '?')
_retirer_question('en/faq.html', 'What is “Insert my template” for?')
# B10. « Pour information : ce que l'app n'a pas pu vérifier » n'existe plus ; c'est l'onglet « Limites »
#      de la liste « Choses à compléter » (choses_a_completer.dart). La 2e question est renommée.
_faq('faq.html', 'La petite ligne grise ' + q('Pour information' + NB + ": ce que l'app n'a pas pu vérifier") + " n'est pas une tâche" + NB + ': elle explique',
     "L'onglet " + q('Limites') + " de la liste n'est pas une tâche" + NB + ': il explique')
_faq('faq.html', 'Que veut dire ' + q('Pour information' + NB + ": ce que l'app n'a pas pu vérifier") + NB + '?',
     "Que veut dire l'onglet " + q('Limites') + NB + '?')
_faq('faq.html', 'Cette petite ligne grise de la carte ' + q('Choses à compléter') + ", sur l'accueil, n'est pas une tâche. Elle signale ce que la vérification automatique n'a pas pu établir. Touchez-la pour lire le détail, sous " + q('Limites') + '.',
     'Cet onglet de la liste ' + q('Choses à compléter') + " n'est pas une tâche. Il signale ce que la vérification automatique n'a pas pu établir.")
_faq('en/faq.html', "The small grey line “For your information: what the app couldn't check” is not a task: it explains",
     'The “Limits” tab of the list is not a task: it explains')
_faq('en/faq.html', "What does “For your information: what the app couldn't check” mean?", 'What does the “Limits” tab mean?')
_faq('en/faq.html', 'This small grey line on the “To do” card, on the home screen, is not a task. It points out what the automatic check could not establish. Tap it to read the details, under “Limits”.',
     'This tab of the “To do” list is not a task. It points out what the automatic check could not establish.')
# B11. Photos : « Prenez-vous des photos de vos patients pendant vos rendez-vous ? » (question_photos_profil.dart).
_faq('faq.html', q('Prenez-vous des photos pendant vos rendez-vous' + NB + '?'), q('Prenez-vous des photos de vos patients pendant vos rendez-vous' + NB + '?'))
_r('en/faq.html', 'Do you take photos during your appointments?', 'Do you take photos of your patients during your appointments?', 2)
# B12. Titre de section : la page s'appelle « Finances » dans l'app (l'ancre #centre-financier ne change pas).
_r('faq.html', '<a href="#centre-financier">Centre financier</a>', '<a href="#centre-financier">Finances</a>', 1)
_r('faq.html', '<h2 id="centre-financier">Centre financier</h2>', '<h2 id="centre-financier">Finances</h2>', 1)
_r('en/faq.html', '<a href="#financial-centre">Financial Centre</a>', '<a href="#financial-centre">Finances</a>', 1)
_r('en/faq.html', '<h2 id="financial-centre">Financial Centre</h2>', '<h2 id="financial-centre">Finances</h2>', 1)
# B13. EN : menu « Finances » (pas « Finance ») et « Help and feedback » (pas « Help & feedback »).
_r('en/faq.html', '“Finance”', '“Finances”', 48)
_r('en/app-tour.html', '“Finance”', '“Finances”', 2)
_r('en/faq.html', '“Help &amp; feedback”', '“Help and feedback”', 2)
_r('en/faq.html', '“Help & feedback”', '“Help and feedback”', 2)
_r('en/index.html', '“Help & feedback”', '“Help and feedback”', 1)
# B14. EN : bilan = “Assessment”, “See the assessment”, “Edit the assessment” (boutons_dossier.dart), 3 réponses.
_r('en/faq.html', 'tap “Summary”, then', 'tap “Assessment”, then', 6)
_r('en/faq.html', '“See the summary”', '“See the assessment”', 4)
_r('en/faq.html', '“Edit the summary”', '“Edit the assessment”', 4)
# B15. EN : trouver un créneau = “Visit duration”, “View suggestions” (corrections_traductions.dart).
_faq('en/faq.html', '“Duration of the visit”', '“Visit duration”')
_faq('en/faq.html', '“See the suggestions”', '“View suggestions”')
# B16. EN : le bouton s'appelle “Find a time slot” (internationalization.dart) ; 9 pages.
for f, n in (('en/index.html', 1), ('en/clinic-management-software-canada.html', 1), ('en/denturism.html', 3),
             ('en/dietitian-software.html', 1), ('en/kinesiology.html', 1), ('en/mobile-blood-draw.html', 1),
             ('en/osteopathy.html', 1), ('en/psychoeducation-special-education.html', 1), ('en/social-work.html', 1)):
    s = _lire(f); k = len(re.findall(r'Find a time(?! slot)', s))
    if k != n: erreurs.append(f'{f} : « Find a time » {k} fois au lieu de {n}'); continue
    TEXTES[f] = re.sub(r'Find a time(?! slot)', 'Find a time slot', s)
# B17. EN : « PTI pour une collègue » = “Care plan (PTI) for a colleague” (traductions_en.dart).
_r('en/home-care-nursing.html', '“Care plan for a colleague”', '“Care plan (PTI) for a colleague”', 1)
# B18. Où je vois mes patients : « Où je vois mes patients », « À domicile », « Ajouter un lieu »
#      (reglage_lieu_pratique.dart) ; chaque patient est « Vu à domicile » ou au nom du lieu (choix_lieu_patient.dart).
_r('logiciel-clinique-sante.html',
   'Dans votre profil, choisissez «&nbsp;Mes patients viennent à moi&nbsp;», «&nbsp;Chez mes patients&nbsp;» ou «&nbsp;Les deux&nbsp;». Avec «&nbsp;Les deux&nbsp;», chaque patient a son choix «&nbsp;Vu à la clinique&nbsp;» ou «&nbsp;Vu à domicile&nbsp;», et',
   'Dans votre profil, section «&nbsp;Où je vois mes patients&nbsp;», cochez «&nbsp;À domicile&nbsp;» si vous voyez des patients chez eux, et touchez «&nbsp;Ajouter un lieu&nbsp;» pour votre clinique. Chaque patient est alors noté «&nbsp;Vu à domicile&nbsp;» ou au nom de votre clinique, et', 1)
_r('logiciel-clinique-sante.html',
   'Oui. Choisissez «&nbsp;Les deux&nbsp;» dans votre profil&nbsp;: chaque patient est noté «&nbsp;Vu à la clinique&nbsp;» ou «&nbsp;Vu à domicile&nbsp;».',
   'Oui. Dans votre profil, laissez «&nbsp;À domicile&nbsp;» coché et touchez «&nbsp;Ajouter un lieu&nbsp;» pour votre clinique&nbsp;: chaque patient est noté «&nbsp;Vu à domicile&nbsp;» ou au nom de votre clinique.', 1)
_r('logiciel-clinique-sante.html',
   'Oui. Choisissez « Les deux » dans votre profil : chaque patient est noté « Vu à la clinique » ou « Vu à domicile ».',
   'Oui. Dans votre profil, laissez « À domicile » coché et touchez « Ajouter un lieu » pour votre clinique : chaque patient est noté « Vu à domicile » ou au nom de votre clinique.', 1)
_r('logiciel-massotherapie-a-domicile.html',
   'Oui. Dans votre profil, choisissez « Les deux » : chaque client est noté « Vu à la clinique » ou « Vu à domicile », et',
   'Oui. Dans votre profil, laissez « À domicile » coché et touchez « Ajouter un lieu » pour votre local : chaque client est noté « Vu à domicile » ou au nom de votre local, et', 2)
_r('en/clinic-software.html',
   "In your profile, choose “My patients come to me”, “At my patients' homes” or “Both”. With “Both”, each patient is marked “Seen at the clinic” or “Seen at home”, and",
   'In your profile, under “Where I see my patients”, check “At home” if you see patients at home, and tap “Add a location” for your clinic. Each patient is then marked “Seen at home” or with the name of your clinic, and', 1)
_r('en/clinic-software.html',
   'Yes. Choose “Both” in your profile: each patient is marked “Seen at the clinic” or “Seen at home”.',
   'Yes. In your profile, keep “At home” checked and tap “Add a location” for your clinic: each patient is marked “Seen at home” or with the name of your clinic.', 2)
_r('en/massage-therapy.html',
   'Yes. In your profile, choose \\"Both\\": each client is marked \\"Seen at the clinic\\" or \\"Seen at home\\", and',
   'Yes. In your profile, keep \\"At home\\" checked and tap \\"Add a location\\" for your clinic: each client is marked \\"Seen at home\\" or with the name of your clinic, and', 1)
_r('en/massage-therapy.html',
   'Yes. In your profile, choose &quot;Both&quot;: each client is marked &quot;Seen at the clinic&quot; or &quot;Seen at home&quot;, and',
   'Yes. In your profile, keep &quot;At home&quot; checked and tap &quot;Add a location&quot; for your clinic: each client is marked &quot;Seen at home&quot; or with the name of your clinic, and', 1)

# C. Parcours d'une nouvelle personne (textes proposés par Claude Code le 22/12, EN ATTENTE du oui de Nancy).
# C1. Les dossiers restent consultables et exportables PENDANT 90 JOURS (comme le dit déjà la FAQ).
_r('tarifs.html', "À la fin de l'essai, vos dossiers restent consultables et exportables, même si vous ne vous abonnez pas.",
   "À la fin de l'essai, vos dossiers restent consultables et exportables pendant 90 jours, même si vous ne vous abonnez pas.", 1)
_r('en/pricing.html', "When the trial ends, your records stay available to view and export, even if you don't subscribe.",
   "When the trial ends, your records stay available to view and export for 90 days, even if you don't subscribe.", 1)
_r('tarifs.html', 'Les périodes commencées ne sont pas remboursées. Vos dossiers restent consultables et exportables.',
   'Les périodes commencées ne sont pas remboursées. Vos dossiers restent ensuite consultables et exportables pendant 90 jours.', 2)
_r('en/pricing.html', 'Periods already started are not refunded. Your records stay available to view and export.',
   'Periods already started are not refunded. Your records then stay available to view and export for 90 days.', 2)
# C2. « Comment s'abonner » (texte laissé par la partie 3) : la page Abonnement, et l'achat dans l'app sur iPhone et iPad.
_r('tarifs.html', "<p>L'abonnement se fait sur ce site, en ligne. Vous recevrez un courriel avant la fin de votre essai avec le lien pour vous abonner.</p>",
   "<p>L'abonnement se fait en ligne, sur la page <a href=\"abonnement.html\">Abonnement</a> de ce site. Sur iPhone et iPad, vous pouvez aussi vous abonner dans l'application. Vous recevrez un courriel avant la fin de votre essai avec le lien pour vous abonner.</p>", 1)
_r('en/pricing.html', "<p>You subscribe on this website, online. Before your trial ends, you'll get an email with the link to subscribe.</p>",
   "<p>You subscribe online, on this website's <a href=\"subscribe.html\">Subscribe</a> page. On iPhone and iPad, you can also subscribe in the app. Before your trial ends, you'll get an email with the link to subscribe.</p>", 1)
# C3. FAQ « essai terminé » : où s'abonner (lien dans la copie visible seulement, pas dans le JSON-LD).
_faq('faq.html', 'Pour continuer, suivez les indications de la fenêtre ' + q('Essai terminé') + '.',
     "Pour continuer, abonnez-vous sur la page Abonnement de ce site (le lien est aussi dans le courriel reçu avant la fin de l'essai). Sur iPhone et iPad, vous pouvez aussi vous abonner dans l'application.",
     apres_vis='Pour continuer, abonnez-vous sur la page <a href="abonnement.html">Abonnement</a> de ce site (le lien est aussi dans le courriel reçu avant la fin de l&#x27;essai). Sur iPhone et iPad, vous pouvez aussi vous abonner dans l&#x27;application.')
_faq('en/faq.html', 'To continue, follow the instructions in the “Trial ended” window.',
     "To continue, subscribe on this website's Subscribe page (the link is also in the email you get before your trial ends). On iPhone and iPad, you can also subscribe in the app.",
     apres_vis='To continue, subscribe on this website&#x27;s <a href="subscribe.html">Subscribe</a> page (the link is also in the email you get before your trial ends). On iPhone and iPad, you can also subscribe in the app.')

# C4 (audit du 22/12). Sur iPhone et iPad, la fenêtre s'appelle « Abonnement requis » (fenetres.dart, iOS).
_faq('faq.html', 'la fenêtre ' + q('Essai terminé') + " s'ouvre.", 'la fenêtre ' + q('Essai terminé') + " s'ouvre (sur iPhone et iPad" + NB + ': ' + q('Abonnement requis') + ').')
_faq('en/faq.html', 'the “Trial ended” window opens.', 'the “Trial ended” window opens (on iPhone and iPad: “Subscription required”).')
# B13 bis (audit du 22/12). « Finance » sans guillemets, dans deux phrases (copie visible + JSON-LD).
_r('en/faq.html', 'go to Finance → ', 'go to Finances → ', 2)
_r('en/faq.html', 'separately in Finance → ', 'separately in Finances → ', 2)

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

# ---------------------------------------------------------------- partie 9 (22/12/2026) — EN ATTENTE du oui de Nancy (22/12)
# Page d'abonnement (parcours d'une nouvelle personne, C #12 et C #15) :
#  a) une abonnée par l'App Store (etat.source === 'apple') était envoyée au portail Stripe, qui ne connaît pas son
#     abonnement : elle lit maintenant où le gérer (Réglages d'iOS, comme l'écran d'achat de l'app) ;
#  b) une ANCIENNE abonnée (période payée, statut autre que l'essai) lisait « Votre essai est terminé ».
# Tout en mémoire : rien n'est écrit si un seul compte n'est pas exact.
erreurs = []
P9 = {
    'abonnement.html': {
        'apple': '<div id="msg-actif-apple" class="ok" hidden>Votre abonnement est actif. Il est payé par l&#x27;App Store&nbsp;: pour le gérer ou l&#x27;annuler, sur votre iPhone ou iPad, ouvrez Réglages → votre nom → Abonnements. Vous payez plutôt sur ce site&nbsp;? <a href="https://billing.stripe.com/p/login/00wdRb1P0enlfZGassbV600" rel="nofollow">Gérer mon abonnement</a>.</div>',
        'fin': '<p id="msg-fin-abonnement" class="avis" hidden>Votre abonnement est terminé. Vos dossiers sont là&nbsp;: abonnez-vous de nouveau pour continuer à ajouter des rendez-vous, des notes et des reçus. Sans abonnement, ils restent consultables et exportables en lecture seule pendant 90 jours.</p>',
        'termine_debut': '<p id="msg-termine" class="avis" hidden>Votre essai est terminé.',
    },
    'en/subscribe.html': {
        'apple': '<div id="msg-actif-apple" class="ok" hidden>Your subscription is active. It is paid through the App Store: to manage or cancel it, on your iPhone or iPad, open Settings → your name → Subscriptions. Paying on this website instead? <a href="https://billing.stripe.com/p/login/00wdRb1P0enlfZGassbV600" rel="nofollow">Manage my subscription</a>.</div>',
        'fin': '<p id="msg-fin-abonnement" class="avis" hidden>Your subscription has ended. Your records are there: subscribe again to keep adding appointments, notes and receipts. Without a subscription, they stay viewable and exportable in read-only mode for 90 days.</p>',
        'termine_debut': '<p id="msg-termine" class="avis" hidden>Your trial has ended.',
    },
}
nouveaux = {}
for f, t in P9.items():
    s = open(f, encoding='utf-8').read()
    # a) le bloc Apple, juste après le bloc Stripe (msg-actif) ; le JS choisit lequel montrer.
    i = s.find('<div id="msg-actif" class="ok" hidden>')
    j = s.find('</div>', i) + len('</div>') if i >= 0 else -1
    if s.count('<div id="msg-actif" class="ok" hidden>') != 1 or j < len('</div>'):
        erreurs.append(f'{f} : bloc msg-actif trouvé {s.count(chr(60) + "div id=" + chr(34) + "msg-actif" + chr(34))} fois'); continue
    s = s[:j] + '\n' + t['apple'] + s[j:]
    js_a = "      $('msg-actif').hidden = false;\n"
    if s.count(js_a) != 1: erreurs.append(f'{f} : affichage de msg-actif trouvé {s.count(js_a)} fois'); continue
    # Contre-audit (m1) : pas de bloc de parrainage pour une abonnée App Store (le crédit va à une facture Stripe).
    s = s.replace(js_a, "      $(etat.source === 'apple' ? 'msg-actif-apple' : 'msg-actif').hidden = false;\n      if (etat.source === 'apple') return;\n")
    # b) le message de fin d'abonnement, juste avant celui de fin d'essai.
    if s.count(t['termine_debut']) != 1: erreurs.append(f'{f} : msg-termine trouvé {s.count(t["termine_debut"])} fois'); continue
    s = s.replace(t['termine_debut'], t['fin'] + '\n' + t['termine_debut'])
    js_b = "    else { $('msg-termine').hidden = false; }\n"
    if s.count(js_b) != 1: erreurs.append(f'{f} : affichage de msg-termine trouvé {s.count(js_b)} fois'); continue
    s = s.replace(js_b, "    else { $(etat && etat.statut !== 'essai' && etat.periode_fin ? 'msg-fin-abonnement' : 'msg-termine').hidden = false; }\n")
    nouveaux[f] = s
if erreurs or len(nouveaux) != 2:
    print('ARRÊT (partie 9) — à vérifier :'); print('\n'.join(erreurs) or 'fichiers manquants')
    print(REMETTRE); sys.exit(1)
for f, s in nouveaux.items():
    open(f, 'w', encoding='utf-8').write(s)
print("OK (partie 9) : page d'abonnement, FR et EN (abonnée App Store, ancienne abonnée) — EN ATTENTE du oui de Nancy")

# ---------------------------------------------------------------- partie 10 (22/12/2026) — EN ATTENTE du oui de Nancy (22/12)
# Textes NOUVEAUX, EN ATTENTE du oui de Nancy (22/12) :
#   A. case postale et conditions du 1er janvier 2027 (conditions.html, en/terms.html : les seules pages qui montrent
#      une adresse), textes de docs/lancement/PARTIE10_ADRESSE_ET_CONDITIONS.md du dépôt de l'app (voir plus bas) ;
#   B. appareils et réservation en ligne : une phrase visible sur chaque page de MÉTIER (logiciel-* et leurs
#      équivalents en/) et de COMPARAISON (cliniq-pro-ou-*, alternatives à Jane, classements), qui nomme
#      iPhone, iPad et Android, et la réservation en ligne (page reservation-en-ligne.html / en/online-booking.html ;
#      la page des patients est rdv/ : seulement les lieux où la professionnelle ou le professionnel a des heures
#      fixes, clinique, CHSLD, résidence ; le domicile reste au téléphone). Si la page dit déjà l'un des deux, la
#      phrase ne le répète pas. Les appareils s'écrivent TOUJOURS « iPhone, iPad et Android » / « iPhone, iPad and
#      Android » : variante_une_boutique.py vise exactement ces mots (une seule boutique en ligne).
#   C. parcours d'une nouvelle personne (docs/audit/PARCOURS_NOUVELLE_PERSONNE_2026-12-22.md du dépôt de l'app),
#      ce qui restait après les parties 8 et 9 : n° 8 (FAQ « fin de l'essai » : le compte à rebours et le message
#      « Votre essai est terminé » sont ceux d'Android ; sur iPhone, l'avis arrive par courriel — app 458,
#      choses_a_completer.dart, « !isiOS » ; courriels-fin-essai envoie à tout compte en essai, sans regarder
#      l'appareil) et n° 10 (soins de pieds : « restent consultables » → pendant 90 jours). N° 9 : fait (partie 8,
#      C2 et C3). N° 12 : fait (partie 9).
# Tout en mémoire (comme la partie 8) : si un seul compte n'est pas exact, rien n'est écrit.
erreurs = []
TEXTES = {}
APP_FR = 'iPhone, iPad et Android'
APP_EN = 'iPhone, iPad and Android'
RV_FR = '<a href="reservation-en-ligne.html">réservation en ligne</a> pour les lieux où vous avez des heures fixes (clinique, CHSLD, résidence)'
RV_EN = '<a href="online-booking.html">online booking</a> for the places where you have set hours (clinic, long-term care home, residence)'
B_FR = {'tout': f"L'application s'installe sur {APP_FR} et comprend la {RV_FR}.",
        'appareils': f"L'application s'installe sur {APP_FR}.",
        'reservation': f"L'application comprend la {RV_FR}."}
B_EN = {'tout': f'The app installs on {APP_EN} and includes {RV_EN}.',
        'appareils': f'The app installs on {APP_EN}.',
        'reservation': f'The app includes {RV_EN}.'}
for f in FR + EN:
    t = open(f, encoding='utf-8').read()
    if APP_FR in t or APP_EN in t: erreurs.append(f'{f} : « {APP_FR} » déjà présent (partie 10 déjà faite ?)')
_BREF = re.compile(r'<p class="intro"><strong>(?:En bref|Short answer|In short)[^<]*</strong>.*?</p>', re.S)
def _bref(f, phrase):
    """Ajoute la phrase à la fin du paragraphe « En bref » (le premier résumé de la page), qui doit être unique."""
    s = _lire(f); m = _BREF.findall(s)
    if len(m) != 1: erreurs.append(f'{f} : paragraphe « En bref » trouvé {len(m)} fois au lieu de 1'); return
    TEXTES[f] = s.replace(m[0], m[0][:-len('</p>')] + ' ' + phrase + '</p>')
# B1. Pages de métier : la phrase entière, sauf là où la page dit déjà l'un des deux.
#     - gestion de clinique : la section « L'agenda de votre clinique » nomme déjà la réservation en ligne → appareils seulement ;
#     - soins infirmiers (FR) : la FAQ dit déjà « Android et sur iPhone ou iPad » → réservation seulement ;
#     - clinique santé : la FAQ dit « Android et iPhone (téléphone et tablette) » → réservation seulement dans le
#       « En bref », et la FAQ nomme l'iPad (copie visible + JSON-LD, B3).
METIER = (('logiciel-clinique-sante.html', 'clinic-software.html', 'reservation', 'reservation'),
          ('logiciel-denturologie.html', 'denturism.html', 'tout', 'tout'),
          ('logiciel-dietetiste-nutritionniste.html', 'dietitian-software.html', 'tout', 'tout'),
          ('logiciel-documentation-clinique.html', 'clinical-documentation-software.html', 'tout', 'tout'),
          ('logiciel-esthetique-medicale-a-domicile.html', 'medical-aesthetics.html', 'tout', 'tout'),
          ('logiciel-gestion-clinique-canada.html', 'clinic-management-software-canada.html', 'appareils', 'appareils'),
          ('logiciel-inhalotherapie-a-domicile.html', 'respiratory-therapy.html', 'tout', 'tout'),
          ('logiciel-kinesiologie.html', 'kinesiology.html', 'tout', 'tout'),
          ('logiciel-massotherapie-a-domicile.html', 'massage-therapy.html', 'tout', 'tout'),
          ('logiciel-orthophonie-a-domicile.html', 'speech-therapy.html', 'tout', 'tout'),
          ('logiciel-osteopathie.html', 'osteopathy.html', 'tout', 'tout'),
          ('logiciel-physiotherapie-ergotherapie-a-domicile.html', 'physiotherapy-occupational-therapy.html', 'tout', 'tout'),
          ('logiciel-prelevements-a-domicile.html', 'mobile-blood-draw.html', 'tout', 'tout'),
          ('logiciel-psychoeducation-education-specialisee.html', 'psychoeducation-special-education.html', 'tout', 'tout'),
          ('logiciel-sante-mentale-a-domicile.html', 'mental-health.html', 'tout', 'tout'),
          ('logiciel-services-a-domicile.html', 'home-care-services-software.html', 'tout', 'tout'),
          ('logiciel-soins-de-plaies-et-stomies.html', 'wound-and-ostomy-care.html', 'tout', 'tout'),
          ('logiciel-soins-dentaires-a-domicile.html', 'dental-care.html', 'tout', 'tout'),
          ('logiciel-soins-infirmiers-a-domicile.html', 'home-care-nursing.html', 'reservation', 'tout'),
          ('logiciel-soins-podologiques.html', 'foot-care.html', 'tout', 'tout'),
          ('logiciel-travail-social.html', 'social-work.html', 'tout', 'tout'))
if len(glob.glob('logiciel-*.html')) != len(METIER): erreurs.append(f'{len(glob.glob("logiciel-*.html"))} pages logiciel-* au lieu de {len(METIER)} : une page de métier ajoutée ou retirée')
for fr, en, kfr, ken in METIER:
    _bref(fr, B_FR[kfr]); _bref('en/' + en, B_EN[ken])
# B2. Pages de comparaison.
#     - Jane, Owl Practice, Yocale : le paragraphe des fonctions de CliniQ Pro finit par « sur Android et iPhone. » ;
#       aucune mention de la réservation en ligne de CliniQ Pro → appareils + réservation, au même style télégraphique ;
#     - GOrendezvous : la réservation est déjà dans le tableau → appareils seulement ;
#     - Colib, CompanyOn : le tableau dit « Oui, Android et iPhone » et la réservation y est déjà → l'iPad s'ajoute
#       (et, pour Colib, dans la réponse « logiciel Web », copie visible + JSON-LD) ;
#     - alternatives à Jane : rien sur les appareils ni la réservation de CliniQ Pro → la phrase entière, dans le
#       paragraphe « CliniQ Pro réunit tout dans une seule application » ;
#     - classements (meilleurs logiciels FR/EN, best clinic software EN) : la réservation est déjà dans la liste
#       « Agenda » de CliniQ Pro → appareils seulement, au premier paragraphe de la section « 1. CliniQ Pro ».
for nom in ('jane', 'owl-practice', 'yocale'):
    _r(f'cliniq-pro-ou-{nom}.html', 'En français et en anglais, sur Android et iPhone.</p>',
       f'En français et en anglais, sur {APP_FR}. ' + RV_FR.replace('">réservation', '">Réservation', 1) + '.</p>', 1)
    _r(f'en/cliniq-pro-vs-{nom}.html', 'In English and French, on Android and iPhone.</p>',
       f'In English and French, on {APP_EN}. ' + RV_EN.replace('">online booking', '">Online booking', 1) + '.</p>', 1)
_r('cliniq-pro-ou-gorendezvous.html', 'En français et en anglais, sur Android et iPhone.</p>', f'En français et en anglais, sur {APP_FR}.</p>', 1)
_r('en/cliniq-pro-vs-gorendezvous.html', 'In English and French, on Android and iPhone.</p>', f'In English and French, on {APP_EN}.</p>', 1)
for nom in ('colib', 'companyon'):
    _r(f'cliniq-pro-ou-{nom}.html', '<td>Oui, Android et iPhone</td>', f'<td>Oui, sur {APP_FR}</td>', 1)
    _r(f'en/cliniq-pro-vs-{nom}.html', '<td>Yes, Android and iPhone</td>', f'<td>Yes, on {APP_EN}</td>', 1)
_faq('cliniq-pro-ou-colib.html', 'une application installée sur Android et iPhone, conçue', f'une application installée sur {APP_FR}, conçue')
_faq('en/cliniq-pro-vs-colib.html', 'an app installed on Android and iPhone, designed', f'an app installed on {APP_EN}, designed')
_r('alternatives-jane-app-canada.html', 'le sommaire annuel pour le comptable sont au même endroit.</p>',
   'le sommaire annuel pour le comptable sont au même endroit. ' + B_FR['tout'] + '</p>', 1)
_r('en/jane-app-alternatives-canada.html', 'the yearly summary for your accountant are in the same place.</p>',
   'the yearly summary for your accountant are in the same place. ' + B_EN['tout'] + '</p>', 1)
_r('meilleurs-logiciels-sante-a-son-compte-canada.html', 'propose une heure au bon endroit.</p>\n<p><strong>Tout ce qui est inclus',
   'propose une heure au bon endroit. ' + B_FR['appareils'] + '</p>\n<p><strong>Tout ce qui est inclus', 1)
for f in ('en/best-software-self-employed-health-professionals-canada.html', 'en/best-clinic-software-canada.html'):
    _r(f, 'suggests a time in the right place.</p>\n<p><strong>Everything included', 'suggests a time in the right place. ' + B_EN['appareils'] + '</p>\n<p><strong>Everything included', 1)
# B3. Clinique santé : la FAQ « logiciel ou application ? » nomme l'iPad (copie visible + JSON-LD).
_faq('logiciel-clinique-sante.html', 'une application mobile pour Android et iPhone (téléphone et tablette) qui fait',
     f'une application mobile pour téléphone et tablette, sur {APP_FR}, qui fait')
_faq('en/clinic-software.html', 'a mobile app for Android and iPhone (phone and tablet) that does',
     f'a mobile app for phone and tablet, on {APP_EN}, that does')

# C8. FAQ « Que se passe-t-il à la fin de mon essai gratuit ? » : le compte à rebours et le message de fin sont
#     ceux d'Android. App 458, choses_a_completer.dart : « !isiOS && statut == 'essai' && jours <= 7 » pour le
#     compte à rebours ; sur iPhone, le bandeau dit « Création désactivée sur ce compte. Vos dossiers restent
#     consultables et exportables. » (EN : “Creating is turned off for this account. …”, traductions_en.dart).
#     Le courriel de fin d'essai (courriels-fin-essai) part à tout compte en essai, quel que soit l'appareil.
_faq('faq.html', "Dans les 7 derniers jours, l'accueil vous avertit" + NB + ':', "Sur Android, dans les 7 derniers jours, l'accueil vous avertit" + NB + ':')
_faq('faq.html', '(ou ' + q('Votre essai gratuit se termine demain.') + ').',
     '(ou ' + q('Votre essai gratuit se termine demain.') + "). Sur iPhone et iPad, ce compte à rebours ne s'affiche pas" + NB + ": l'avis vous arrive par courriel avant la fin de l'essai.")
_faq('faq.html', q('Votre essai est terminé. Vos dossiers restent consultables et exportables.') + ' Si vous essayez',
     q('Votre essai est terminé. Vos dossiers restent consultables et exportables.') + ' Sur iPhone et iPad, ce message commence par ' + q('Création désactivée sur ce compte.') + ' au lieu de ' + q('Votre essai est terminé.') + ' Si vous essayez')
_faq('en/faq.html', 'During the last 7 days, the home screen warns you:', 'On Android, during the last 7 days, the home screen warns you:')
_faq('en/faq.html', '(or “Your free trial ends tomorrow.”).',
     "(or “Your free trial ends tomorrow.”). On iPhone and iPad, this countdown isn't shown: the notice comes by email before your trial ends.")
_faq('en/faq.html', '“Your trial has ended. Your records can still be viewed and exported.” If you try',
     '“Your trial has ended. Your records can still be viewed and exported.” On iPhone and iPad, the message reads “Creating is turned off for this account. Your records remain viewable and exportable.” If you try')
# C10. Soins de pieds : la lecture seule dure 90 jours (conditions, art. 14.1), copie visible + JSON-LD.
_faq('logiciel-soins-podologiques.html', 'vos dossiers restent consultables et exportables.', 'vos dossiers restent consultables et exportables pendant 90 jours.')
_faq('en/foot-care.html', 'your records stay viewable and exportable.', 'your records stay viewable and exportable for 90 days.')
# C11 (examen du 22/12) : FAQ de l'accueil « Est-ce que ça marche sur iPhone ? » / « Does it work on iPhone? » :
#     elle parlait encore au futur après la bascule. Copie visible + JSON-LD, FR et EN (aucune entité HTML dans ces
#     phrases). variante_une_boutique.py vise exactement ces deux phrases (une seule boutique en ligne).
_faq('index.html', 'Oui. CliniQ Pro sera offerte en même temps sur Android et iPhone, sur téléphone comme sur tablette.',
     'Oui. CliniQ Pro est offerte sur Android, iPhone et iPad, sur téléphone comme sur tablette.')
_faq('en/index.html', 'Yes. CliniQ Pro will be available at the same time on Android and iPhone, on phones and tablets.',
     'Yes. CliniQ Pro is available on Android, iPhone and iPad, on phones and tablets.')

# A. Case postale et conditions d'utilisation du 1er janvier 2027 (FR et EN). Textes EN ATTENTE du oui de Nancy (22/12),
#    repris MOT POUR MOT du bloc de docs/lancement/PARTIE10_ADRESSE_ET_CONDITIONS.md (dépôt de l'app, de0a82eb, avec les 8 corrections de l'audit ;
#    textes identiques à la version v7-2027-01-01 de textes_legaux, sauf les liens HTML). Seule différence avec le
#    bloc : _p10 et _p10_motif travaillent dans TEXTES (la même mémoire que B et C), pour que la partie 10 entière
#    soit tout-ou-rien. Le dépôt du site est PUBLIC : l'ancien préambule est visé par un MOTIF, jamais en clair.
#    a) préambule : siège « à Varennes (Québec) » + adresse de correspondance = case postale ;
#    b) date de mise à jour + section « Ce qui a changé le 1er janvier 2027 » ;
#    c) art. 6.1 : les deux façons de payer (site/Stripe, App Store), prix, avis de renouvellement, arrêt, remboursement ;
#    d) art. 14.3 : le bouton de l'app s'appelle « Supprimer mon compte » (458 : afficher_confidentialite.dart).
#    Ailleurs sur le site, aucune adresse (vérifié sur la copie après les parties 1 à 9 : seules ces deux pages).
def _p10(f, avant, apres, attendu=1):
    s = _lire(f); k = s.count(avant)
    if k != attendu: erreurs.append(f'{f} : {k} au lieu de {attendu} : {avant[:70]}'); return
    TEXTES[f] = s.replace(avant, apres)
def _p10_motif(f, motif, apres):
    s = _lire(f); k = len(re.findall(motif, s))
    if k != 1: erreurs.append(f'{f} : préambule trouvé {k} fois au lieu de 1'); return
    TEXTES[f] = re.sub(motif, lambda m: apres, s)
NBSP = '\u00a0'
PORTAIL = 'https://billing.stripe.com/p/login/00wdRb1P0enlfZGassbV600'

# --- conditions.html (FR) ---
F = 'conditions.html'
_p10(F, '<p><em>Dernière mise à jour : 26 novembre 2026</em></p>',
     '<p><em>Dernière mise à jour : 1er janvier 2027</em></p>\n'
     '<h2 id="ce-qui-a-change-2027">Ce qui a changé le 1er janvier 2027</h2>\n'
     '<ul>\n'
     '<li><p>Préambule : l’adresse de correspondance de CliniQ Pro est maintenant une case postale : C. P. 3, succ. Bureau-chef, Varennes (Québec) J3X 1P9.</p></li>\n'
     '<li><p>Article 6.1 : il décrit les deux façons de payer l’abonnement (sur le site, par Stripe ; sur iPhone et iPad, dans l’application, par l’App Store), avec, pour chacune, le prix, l’avis de renouvellement, l’arrêt et le remboursement.</p></li>\n'
     '<li><p>Article 14.3 : il donne le nom du bouton de l’application, « Supprimer mon compte ».</p></li>\n'
     '</ul>\n'
     '<p>Pour un abonnement payé sur le site, le prix et vos droits ne changent pas. Le reste des conditions est inchangé.</p>')
_p10_motif(F, r'dont le siège social est situé au \d+, rue de la \w+, Varennes \(Québec\), J3X ?\d[A-Z]\d représentée',
     'dont le siège social est situé à Varennes (Québec) et dont l’adresse de correspondance est C. P. 3, succ. Bureau-chef, Varennes (Québec) J3X 1P9, représentée')
_p10(F, '<p><strong>Prix.</strong> 44,95 $ par mois ou 449,50 $ par année, en dollars canadiens. Les taxes s’ajoutent selon votre province.</p>',
     '<p><strong>Prix.</strong> Sur le site : 44,95 $ par mois ou 449,50 $ par année, en dollars canadiens ; les taxes s’ajoutent selon votre province. Dans l’application sur iPhone et iPad, par l’App Store : 49,99 $ par mois ou 499,99 $ par année, en dollars canadiens ; le prix affiché par l’App Store au moment de l’achat fait foi, et les taxes applicables sont perçues par Apple.</p>')
_p10(F, '<p><strong>Paiement.</strong> L’abonnement se paie d’avance. Le paiement est traité par le fournisseur Stripe.</p>',
     '<p><strong>Paiement.</strong> L’abonnement se paie d’avance, de l’une des deux façons suivantes : sur le site de CliniQ Pro, par carte, le paiement étant alors traité par le fournisseur Stripe ; ou, sur iPhone et iPad, dans l’application, par l’App Store lorsque l’abonnement y est offert, le paiement étant alors encaissé par Apple selon les conditions de l’App Store.</p>')
_p10(F, '<p>Nous vous envoyons un avis de renouvellement trente (30) jours avant la date automatique de renouvellement d’un abonnement annuel.</p>',
     '<p>Pour un abonnement annuel payé sur le site, nous vous envoyons un avis de renouvellement par courriel au moins trente (30) jours avant la date du renouvellement automatique. Pour un abonnement payé par l’App Store, la date du renouvellement est indiquée dans Réglages → votre nom → Abonnements, sur votre iPhone ou iPad.</p>')
_p10(F, '<p><strong>Arrêt.</strong> Vous pouvez arrêter votre abonnement à tout moment via la Plateforme «' + NBSP + 'gérer mon abonnement' + NBSP + '». Vous gardez l’accès à la Plateforme uniquement jusqu’à la fin de la période payée.</p>',
     '<p><strong>Arrêt.</strong> Vous pouvez arrêter votre abonnement à tout moment, là où vous l’avez payé : sur le site, par le lien « <a href="' + PORTAIL + '" rel="nofollow">Gérer mon abonnement</a> » de la page « <a href="abonnement.html">S’abonner</a> » du site (portail de paiement Stripe) ; par l’App Store, dans Réglages → votre nom → Abonnements, sur votre iPhone ou iPad, au moins 24 heures avant le renouvellement. Vous gardez l’accès à la Plateforme uniquement jusqu’à la fin de la période payée.</p>')
_p10(F, '<p>Toute période mensuelle ou annuelle commencée n’est pas remboursée, sauf si une loi s’applique à l’Utilisateur et lui donne ce droit.</p>',
     '<p>Toute période mensuelle ou annuelle commencée n’est pas remboursée, sauf si une loi s’applique à l’Utilisateur et lui donne ce droit. Un abonnement payé par l’App Store ne peut être remboursé que par Apple, selon ses propres règles ; CliniQ Pro ne peut pas effectuer ce remboursement.</p>')
_p10(F, '<p>Vous pouvez demander la fermeture de votre compte directement sur la Plateforme.</p>',
     '<p>Vous pouvez demander la fermeture de votre compte directement sur la Plateforme, par le bouton « Supprimer mon compte » (Paramètres → Confidentialité et règles).</p>')
_p10(F, ', ou par la page « Fermer mon compte » sur la Plateforme.</p>',
     ', ou par le bouton « Supprimer mon compte » de la Plateforme. La page « <a href="fermeture-compte.html">Fermer mon compte</a> » du site www.cliniqpromobile.ca explique la marche à suivre.</p>')

# --- en/terms.html (EN) ---
F = 'en/terms.html'
_p10(F, '<p><em>Last updated: November 26, 2026</em></p>',
     '<p><em>Last updated: January 1, 2027</em></p>\n'
     '<h2 id="what-changed-2027">What changed on January 1, 2027</h2>\n'
     '<ul>\n'
     '<li><p>Preamble: CliniQ Pro’s mailing address is now a post office box: PO Box 3, Stn Main, Varennes, Quebec J3X 1P9.</p></li>\n'
     '<li><p>Article 6.1: it describes the two ways to pay for the subscription (on the website, through Stripe; on iPhone and iPad, in the app, through the App Store), with the price, renewal notice, stopping and refunds for each.</p></li>\n'
     '<li><p>Article 14.3: it gives the name of the app’s button, “Delete my account”.</p></li>\n'
     '</ul>\n'
     '<p>For a subscription paid on the website, the price and your rights do not change. All other terms are unchanged.</p>')
_p10_motif(F, r'with its head office at \d+, rue de la \w+, Varennes \(Québec\), J3X ?\d[A-Z]\d, represented',
     'with its head office in Varennes (Québec) and its mailing address at PO Box 3, Stn Main, Varennes, Quebec J3X 1P9, represented')
_p10(F, '<p><strong>Price.</strong> $44.95 per month or $449.50 per year, in Canadian dollars. Taxes are added according to your province.</p>',
     '<p><strong>Price.</strong> On the website: $44.95 per month or $449.50 per year, in Canadian dollars; taxes are added according to your province. In the app on iPhone and iPad, through the App Store: $49.99 per month or $499.99 per year, in Canadian dollars; the price shown by the App Store at the time of purchase applies, and applicable taxes are collected by Apple.</p>')
_p10(F, '<p><strong>Payment.</strong> The subscription is paid in advance. Payment is processed by the provider Stripe.</p>',
     '<p><strong>Payment.</strong> The subscription is paid in advance, in one of the following two ways: on the CliniQ Pro website, by card, in which case payment is processed by the provider Stripe; or, on iPhone and iPad, in the app, through the App Store where the subscription is offered there, in which case payment is collected by Apple under the App Store terms.</p>')
_p10(F, '<p>We send you a renewal notice thirty (30) days before the automatic renewal date of an annual subscription.</p>',
     '<p>For an annual subscription paid on the website, we send you a renewal notice by email at least thirty (30) days before the automatic renewal date. For a subscription paid through the App Store, the renewal date is shown in Settings → your name → Subscriptions on your iPhone or iPad.</p>')
_p10(F, '<p><strong>Stopping.</strong> You can stop your subscription at any time on the Platform, under “Manage my subscription”. You keep access to the Platform only until the end of the paid period.</p>',
     '<p><strong>Stopping.</strong> You can stop your subscription at any time, where you paid for it: on the website, through the “<a href="' + PORTAIL + '" rel="nofollow">Manage my subscription</a>” link on the website’s “<a href="subscribe.html">Subscribe</a>” page (Stripe payment portal); through the App Store, in Settings → your name → Subscriptions on your iPhone or iPad, at least 24 hours before renewal. You keep access to the Platform only until the end of the paid period.</p>')
_p10(F, '<p>Any monthly or annual period that has begun is not refunded, unless a law that applies to the User gives them that right.</p>',
     '<p>Any monthly or annual period that has begun is not refunded, unless a law that applies to the User gives them that right. A subscription paid through the App Store can be refunded only by Apple, under its own rules; CliniQ Pro cannot issue that refund.</p>')
_p10(F, '<p>You can ask to close your account directly on the Platform.</p>',
     '<p>You can ask to close your account directly on the Platform, with the “Delete my account” button (Settings → Privacy and rules).</p>')
_p10(F, ', or through the “Close my account” page on the Platform.</p>',
     ', or with the “Delete my account” button on the Platform. The “<a href="close-account.html">Close my account</a>” page of the website www.cliniqpromobile.ca explains the steps.</p>')

# --- contrôles : plus aucune adresse de la maison, case postale présente une fois, rien d'autre touché ---
for f, cp in (('conditions.html', 'C. P. 3, succ. Bureau-chef, Varennes (Québec) J3X 1P9'),
              ('en/terms.html', 'PO Box 3, Stn Main, Varennes, Quebec J3X 1P9')):
    s = TEXTES.get(f, '')
    # Aucune adresse civique de Varennes, aucun autre code postal de Varennes que celui de la case postale.
    if re.search(r'\d+, rue de la \w+, Varennes', s) or re.search(r'J3X ?(?!1P9)\d[A-Z]\d', s):
        erreurs.append(f'{f} : une adresse civique ou un code postal de Varennes reste dans la page')
    if s.count(cp) != 2: erreurs.append(f'{f} : case postale vue {s.count(cp)} fois (2 attendues : préambule et « Ce qui a changé »)')
# A, dernier contrôle : plus aucune adresse civique de la maison sur tout le site (même motif, toutes les pages).
for f in FR + EN:
    g = f.replace('\\', '/')                # sous Windows, glob rend « en\\terms.html »
    t = TEXTES[g] if g in TEXTES else open(f, encoding='utf-8').read()
    if re.search(r'\d+, rue de la \w+, Varennes', t) or re.search(r'J3X ?(?!1P9)\d[A-Z]\d', t):
        erreurs.append(f'{f} : une adresse civique ou un code postal de Varennes autre que la case postale reste')
for f in ('llms.txt', 'sitemap.xml'):   # audit du 22/12 : pas seulement les pages
    if os.path.exists(f) and re.search(r'rue de la \w+, Varennes|J3X ?(?!1P9)\d[A-Z]\d', open(f, encoding='utf-8').read()):
        erreurs.append(f'{f} : une adresse civique ou un code postal de Varennes reste')

# (fin de la partie 10 : comptes de la phrase B, vérification du JSON-LD, puis écriture)
napp = sum(s.count(APP_FR) for f, s in TEXTES.items() if not f.replace('\\', '/').startswith('en/'))
napp_en = sum(s.count(APP_EN) for f, s in TEXTES.items() if f.replace('\\', '/').startswith('en/'))
if (napp, napp_en) != (31, 33): erreurs.append(f"« {APP_FR} » {napp} fois et « {APP_EN} » {napp_en} fois (31 et 33 attendues : 19 + 12 FR, 20 + 13 EN, copies JSON-LD comprises)")
for f, s in TEXTES.items():
    for b in _LD.findall(s):
        try: json.loads(b[len('<script type="application/ld+json">'):-len('</script>')])
        except Exception as e: erreurs.append(f'{f} : JSON-LD invalide après la partie 10 ({e})')
        if 'reservation-en-ligne.html">' in b or 'online-booking.html">' in b: erreurs.append(f'{f} : le lien de la phrase B est entré dans le JSON-LD')
if erreurs:
    print("ARRÊT (partie 10) — rien n'a été écrit par la partie 10 ; à vérifier :"); print('\n'.join(erreurs))
    print(REMETTRE); sys.exit(1)
for f, s in TEXTES.items():
    open(f, 'w', encoding='utf-8').write(s)
print(f'OK (partie 10) : {len(TEXTES)} pages (case postale et conditions, appareils et réservation en ligne, fin de l\'essai sur iPhone, 90 jours, accueil au présent) — EN ATTENTE du oui de Nancy')

# ---------------------------------------------------------------- partie 11 (22/12/2026) — décision de Nancy (Oui, 22/12)
# Retrait de la promesse du PARRAINAGE, FR et EN. Aucune tâche ne crée les codes ni les crédits en production
# (examen A, point A8 : la migration 20261209210000_parrainage renvoie à une « tâche planifiée chaque nuit » qui
# n'existe pas) : le site ne promet donc plus rien tant que la vraie fonction n'existe pas (D-2, plus tard).
#   a) tarifs.html / en/pricing.html : la section « Parrainage » / “Referrals” (titre + paragraphe) ;
#   b) abonnement.html / en/subscribe.html : les deux blocs cachés (code, « sera prêt demain matin »), le texte
#      « Déjà n parrainages… » / “n referrals so far…” et l'appel à mon_parrainage (plus aucun appel au serveur).
# Restent, VOULUS : l'article « Rabais » des conditions (conditions.html, en/terms.html), mot pour mot comme la
# version v7 servie par l'app (il décrit un rabais, il ne promet rien) ; « referral » au sens médical (dietitian-
# software, speech-therapy). Aucune page retirée ; sitemap.xml et llms.txt inchangés (ils ne le mentionnaient pas) ;
# aucun JSON-LD ne le mentionnait (le contrôle final le revérifie quand même, JSON-LD compris).
# Tout en mémoire : si un seul compte n'est pas exact, rien n'est écrit par la partie 11.
erreurs = []
TEXTES = {}
P11 = (
    ('tarifs.html',
     '<h2>Parrainage</h2>\n<p>Une ou un collègue s\'abonne grâce à vous&nbsp;? Cette personne a 10 $ de rabais sur son premier paiement, et vous, 10 $ de rabais sur votre prochaine facture. Une fois abonnée ou abonné, votre code de parrainage est sur la page <a href="abonnement.html">Abonnement</a>&nbsp;: la personne l\'entre au moment de payer.</p>\n'),
    ('en/pricing.html',
     '<h2>Referrals</h2>\n<p>A colleague subscribes thanks to you? They get $10 off their first payment, and you get $10 off your next invoice. Once you subscribe, your referral code is on the <a href="subscribe.html">Subscribe</a> page: they enter it when they pay.</p>\n'),
    ('abonnement.html',
     '<div id="parrain" class="ok" hidden><strong>Parrainage</strong><br>Votre code&nbsp;: <strong id="parrain-code"></strong><br>Une ou un collègue l\'entre au moment de payer son abonnement&nbsp;: cette personne a 10&nbsp;$ de rabais sur son premier paiement, et vous, 10&nbsp;$ de rabais sur votre prochaine facture. <span id="parrain-credits"></span></div>\n'
     '<div id="parrain-bientot" class="ok" hidden><strong>Parrainage</strong><br>Votre code de parrainage sera prêt demain matin, sur cette page.</div>\n'),
    ('abonnement.html',
     "    credits: function (n, c) { return n > 0 ? 'Déjà ' + n + ' parrainage' + (n > 1 ? 's' : '') + ', ' + (c / 100).toLocaleString('fr-CA', { style: 'currency', currency: 'CAD' }) + ' de rabais.' : ''; },\n"),
    ('en/subscribe.html',
     '<div id="parrain" class="ok" hidden><strong>Referral</strong><br>Your code: <strong id="parrain-code"></strong><br>A colleague enters it when they pay for a subscription: they get $10 off their first payment, and you get $10 off your next invoice. <span id="parrain-credits"></span></div>\n'
     '<div id="parrain-bientot" class="ok" hidden><strong>Referral</strong><br>Your referral code will be ready tomorrow morning, on this page.</div>\n'),
    ('en/subscribe.html',
     "    credits: function (n, c) { return n > 0 ? n + ' referral' + (n > 1 ? 's' : '') + ' so far, ' + (c / 100).toLocaleString('en-CA', { style: 'currency', currency: 'CAD' }) + ' off.' : ''; },\n"),
)
APPEL = ("      fetch(SB + '/rest/v1/rpc/mon_parrainage', {\n"
         "        method: 'POST', headers: { 'Content-Type': 'application/json', apikey: CLE, Authorization: 'Bearer ' + jeton }, body: '{}'\n"
         "      }).then(function (r) { if (!r.ok) throw {}; return r.json(); }).then(function (p) {\n"
         "        if (p && p.code) { $('parrain-code').textContent = p.code; $('parrain-credits').textContent = T.credits(p.nb || 0, p.credits_cents || 0); $('parrain').hidden = false; }\n"
         "        else { $('parrain-bientot').hidden = false; }\n"
         "      }).catch(function () {});\n")
for f, avant in P11 + (('abonnement.html', APPEL), ('en/subscribe.html', APPEL)):
    _r(f, avant, '', 1)
# Contrôle final : toute mention restante, sur TOUT ce qui se publie (pages FR et EN, rdv/, llms.txt, js/, sitemap.xml),
# texte visible ET JSON-LD. Seules restent les mentions voulues ci-dessus, au compte exact ; une nouvelle mention
# ailleurs (ou un compte différent) arrête la partie 11 sans rien écrire.
RESTE_PERMIS = {('conditions.html', 'parrain'): 1,          # art. 6.1 « Rabais. Un rabais (parrainage, code promotionnel)… »
                ('en/terms.html', 'referral'): 1,           # art. 6.1 “Discounts. A discount (referral, promotional code)…”
                ('en/dietitian-software.html', 'referral'): 1,   # « une référence » (sens médical)
                ('en/speech-therapy.html', 'referral'): 1}       # idem
MOTS = ('parrain', 'filleul', 'referral', 'referee', 'refer a colleague', 'mon_parrainage',
        '10 $ de rabais', '10&nbsp;$ de rabais', '10 $ de rabais', '$10 off')
publies = [x.replace(os.sep, '/') for x in glob.glob('*.html') + glob.glob('en/*.html') + glob.glob('rdv/*.html') + glob.glob('js/*.js')] \
          + [x for x in ('llms.txt', 'sitemap.xml', 'robots.txt') if os.path.exists(x)]
for f in publies:
    t = (TEXTES[f] if f in TEXTES else open(f, encoding='utf-8').read()).lower()
    for m in MOTS:
        k = t.count(m.lower()); permis = RESTE_PERMIS.get((f, m), 0)
        if k != permis: erreurs.append(f'{f} : « {m} » {k} fois au lieu de {permis}')
for (f, m), k in RESTE_PERMIS.items():
    if f not in publies: erreurs.append(f'{f} : page absente (aucune page ne doit disparaître)')
for f in ('tarifs.html', 'en/pricing.html', 'abonnement.html', 'en/subscribe.html'):
    if f not in TEXTES: erreurs.append(f'{f} : pas modifiée par la partie 11')
for f, s in TEXTES.items():
    for b in _LD.findall(s):
        try: json.loads(b[len('<script type="application/ld+json">'):-len('</script>')])
        except Exception as e: erreurs.append(f'{f} : JSON-LD invalide après la partie 11 ({e})')
if erreurs:
    print("ARRÊT (partie 11) — rien n'a été écrit par la partie 11 ; à vérifier :"); print('\n'.join(erreurs))
    print(REMETTRE); sys.exit(1)
for f, s in TEXTES.items():
    open(f, 'w', encoding='utf-8').write(s)
print(f'OK (partie 11) : {len(TEXTES)} pages (retrait de la promesse du parrainage, FR et EN ; conditions inchangées) — oui de Nancy du 22/12')

# ---------------------------------------------------------------- partie 12 (22/12/2026) — demandée par l'intermédiaire (22/12)
# Guide « Bien démarrer » (bien-demarrer.html / en/getting-started.html) : l'essentiel sur le réseau, en DEUX phrases,
# juste avant « Ce qui reste dans votre ancien système ». Libellés de l'app 458 (3ca0a8be) : « Brouillon enregistré » /
# “Draft saved” (note_dossier_widget.dart:562), « Enregistrer » / “Save” (q4dwc970), « Agenda » / “Schedule”
# (traductions_en.dart:228). Pas de JSON-LD sur ce paragraphe (A). Tout en mémoire : rien n'est écrit si un compte est faux.
erreurs = []
TEXTES = {}
RESEAU = (
    ('bien-demarrer.html', '<h2>Ce qui reste dans votre ancien système</h2>',
     "<p>Sans réseau, une note au dossier ne s'enregistre pas&nbsp;: attendez «&nbsp;Brouillon enregistré&nbsp;» avant de quitter la page, et si une note déjà commencée s'ouvre vide, n'écrivez rien et attendez le réseau. Si «&nbsp;Enregistrer&nbsp;» tourne plus de 30 secondes, fermez l'app, rouvrez-la et vérifiez l'agenda avant de recommencer.</p>\n"),
    ('en/getting-started.html', '<h2>What stays in your previous system</h2>',
     "<p>Without a network connection, a file note is not saved: wait for “Draft saved” before leaving the page, and if a note you already started opens empty, don't type anything and wait for the network. If “Save” keeps spinning for more than 30 seconds, close the app, reopen it and check the Schedule before trying again.</p>\n"),
)
for f, repere, para in RESEAU:
    if _lire(f).count(para.strip()) != 0: erreurs.append(f'{f} : paragraphe du réseau déjà présent (partie 12 déjà faite ?)')
    _r(f, repere, para + repere, 1)
# B. Ce que le site promet sans réseau (relevé du 22/12 sur toute la copie basculée, FR et EN, JSON-LD compris) : aucune
#    page ne dit que l'app marche ENTIÈREMENT sans réseau ; deux formules promettaient trop et sont corrigées, courtes,
#    sans JSON-LD (elles n'y sont pas) :
#    - comparaison Jane : « rien ne se perd » / “nothing is lost” (une note au dossier ne s'enregistre pas sans réseau) ;
#    - classements : « fonctions de base même sans réseau » / “core features even without a connection”.
_r('cliniq-pro-ou-jane.html', '<strong>Sans réseau, chez la patiente ou le patient, rien ne se perd.</strong>',
   "<strong>Sans réseau, chez la patiente ou le patient, vous n'êtes pas bloquée ni bloqué.</strong>", 1)
_r('en/cliniq-pro-vs-jane.html', "<strong>With no signal at your patient's home, nothing is lost.</strong>",
   "<strong>With no signal at your patient's home, you're not stuck.</strong>", 1)
_r('meilleurs-logiciels-sante-a-son-compte-canada.html', 'fonctions de base même sans réseau,',
   'dossiers récents consultables sans réseau (pour enregistrer, il faut le réseau),', 1)
for f in ('en/best-clinic-software-canada.html', 'en/best-software-self-employed-health-professionals-canada.html'):
    _r(f, 'core features even without a connection,', 'recent records viewable without a connection (saving needs the network),', 1)
for f, s in TEXTES.items():
    for b in _LD.findall(s):
        try: json.loads(b[len('<script type="application/ld+json">'):-len('</script>')])
        except Exception as e: erreurs.append(f'{f} : JSON-LD invalide après la partie 12 ({e})')
if erreurs or len(TEXTES) != 7:
    print("ARRÊT (partie 12) — rien n'a été écrit par la partie 12 ; à vérifier :"); print('\n'.join(erreurs) or 'pages manquantes')
    print(REMETTRE); sys.exit(1)
for f, s in TEXTES.items():
    open(f, 'w', encoding='utf-8').write(s)
print(f'OK (partie 12) : {len(TEXTES)} pages (guide « Bien démarrer » : le réseau ; ce que le site promet sans réseau, FR et EN)')

# ---------------------------------------------------------------- partie 13 (22/12/2026) — demandée par l'intermédiaire (22/12)
# Adresse de soutien en ANGLAIS : support@cliniqpromobile.ca (le français garde soutien@). Une seule page anglaise
# servie disait encore soutien@ : en/account-confirmed.html (lien mailto + texte affiché, une ligne, 2 occurrences).
# Restent, VOULUS : la ligne « - Français : soutien@… » de llms.txt (1) et le texte français de js/aide.js (1).
# Contrôle final sur TOUT ce qui se publie en anglais (en/*.html, rdv/*.html, llms.txt, js/*.js, sitemap.xml,
# robots.txt) : soutien@ seulement aux endroits voulus, au compte exact. Tout en mémoire : rien n'est écrit si un
# compte est faux.
erreurs = []
TEXTES = {}
_r('en/account-confirmed.html',
   '<a href="mailto:soutien@cliniqpromobile.ca">soutien@cliniqpromobile.ca</a>',
   '<a href="mailto:support@cliniqpromobile.ca">support@cliniqpromobile.ca</a>', 1)
RESTE_SOUTIEN = {'llms.txt': 1, 'js/aide.js': 1}
publies_en = [x.replace(os.sep, '/') for x in glob.glob('en/*.html') + glob.glob('rdv/*.html') + glob.glob('js/*.js')] \
             + [x for x in ('llms.txt', 'sitemap.xml', 'robots.txt') if os.path.exists(x)]
for f in publies_en:
    t = TEXTES[f] if f in TEXTES else open(f, encoding='utf-8').read()
    k = t.count('soutien@'); permis = RESTE_SOUTIEN.get(f, 0)
    if k != permis: erreurs.append(f'{f} : « soutien@ » {k} fois au lieu de {permis}')
for f, ligne in (('llms.txt', '- Français : soutien@cliniqpromobile.ca'),
                 ('js/aide.js', "Écrivez-nous à soutien@cliniqpromobile.ca.")):
    if ligne not in open(f, encoding='utf-8').read(): erreurs.append(f'{f} : la mention française voulue a changé')
if 'en/account-confirmed.html' in TEXTES and TEXTES['en/account-confirmed.html'].count('support@cliniqpromobile.ca') != 3:
    erreurs.append('en/account-confirmed.html : « support@ » pas 3 fois après la partie 13')
if erreurs or len(TEXTES) != 1:
    print("ARRÊT (partie 13) — rien n'a été écrit par la partie 13 ; à vérifier :"); print('\n'.join(erreurs) or 'page manquante')
    print(REMETTRE); sys.exit(1)
for f, s in TEXTES.items():
    open(f, 'w', encoding='utf-8').write(s)
print(f'OK (partie 13) : {len(TEXTES)} page (adresse de soutien en anglais : support@, en/account-confirmed.html)')

# ---------------------------------------------------------------- partie 14 (22/12/2026) — décision de l'intermédiaire (22/12)
# Réseau : photo ou reçu SEULEMENT. Une NOTE écrite sans réseau n'est plus promise comme gardée ni envoyée toute seule
# (c'est faux pour la note au dossier : sans réseau, rien n'est enregistré, aide 45 et 251). Ce qui attend bien et part
# au retour du réseau, et que le site garde : « une photo de soin ou un reçu de dépense » / “a care photo or an expense
# receipt”. Relevé du 22/12 sur toute la copie basculée (parties 1 à 13), FR et EN, texte visible ET JSON-LD, llms.txt.
# « Consulter » sans réseau (rendez-vous, notes et photos déjà consultés restent visibles) n'est pas une promesse
# d'envoi : gardé. Le texte de Companyon (« Notes cliniques hors ligne, selon sa page… ») décrit un concurrent : gardé.
# Chaque phrase : compte exact (visible + JSON-LD quand la phrase est aux deux endroits). Tout en mémoire : si un seul
# compte n'est pas exact, ou si le contrôle final trouve encore une promesse sur une note, rien n'est écrit.
import html as _html
erreurs = []
TEXTES = {}
P14 = (
    # Accueil FR : liste des fonctions (JSON-LD featureList), liste visible, FAQ « Faut-il Internet ? » (JSON-LD + visible)
    ('index.html',
     "et les notes, photos de soins et reçus sont gardés sur le téléphone puis envoyés au retour du signal (les autres fonctions demandent Internet)",
     "et une photo de soin ou un reçu de dépense est gardé sur le téléphone puis envoyé au retour du signal (les autres fonctions demandent Internet)", 1),
    ('index.html',
     "✓ Sans réseau, vous continuez : notes, photos et reçus gardés sur le téléphone, puis envoyés au retour du signal</li>",
     "✓ Sans réseau : une photo de soin ou un reçu de dépense est gardé sur le téléphone, puis envoyé au retour du signal</li>", 1),
    ('index.html',
     "et une note, une photo de soin ou un reçu de dépense est gardé sur le téléphone, puis part tout seul au retour du réseau.",
     "et une photo de soin ou un reçu de dépense est gardé sur le téléphone, puis part tout seul au retour du réseau.", 2),
    # Accueil EN
    ('en/index.html',
     "and notes, care photos and receipts are kept on the phone then sent when the signal returns (other features need Internet)",
     "and a care photo or an expense receipt is kept on the phone then sent when the signal returns (other features need Internet)", 1),
    ('en/index.html',
     "✓ No signal? Not stuck: notes, photos and receipts kept on the phone, then sent when the signal returns</li>",
     "✓ No signal: a care photo or an expense receipt is kept on the phone, then sent when the signal returns</li>", 1),
    ('en/index.html',
     "and a note, a care photo or an expense receipt is kept on the phone, then sent on its own when the signal returns.",
     "and a care photo or an expense receipt is kept on the phone, then sent on its own when the signal returns.", 2),
    # Services à domicile (FAQ « Faut-il Internet ? », JSON-LD + visible)
    ('logiciel-services-a-domicile.html',
     "et une note, une photo de soin ou un reçu de dépense part tout seul au retour du réseau.",
     "et une photo de soin ou un reçu de dépense part tout seul au retour du réseau.", 2),
    ('en/home-care-services-software.html',
     "and a note, a care photo or an expense receipt is sent on its own when the signal returns.",
     "and a care photo or an expense receipt is sent on its own when the signal returns.", 2),
    # FAQ « Je n'ai pas de réseau, que se passe-t-il ? » (JSON-LD + visible ; mêmes mots, sans apostrophe)
    ('faq.html',
     "Une note en cours et les photos (soins et reçus de dépenses) sont gardées sur le téléphone",
     "Une photo de soin ou un reçu de dépense est gardé sur le téléphone", 2),
    ('en/faq.html',
     "A note in progress and photos (care and expense receipts) are kept on the phone:",
     "A care photo or an expense receipt is kept on the phone:", 2),
    # Comparatifs (tableau Companyon : notre colonne seulement)
    ('cliniq-pro-ou-companyon.html',
     "<td>Notes, photos et reçus gardés sur le téléphone, puis envoyés</td>",
     "<td>Une photo de soin ou un reçu de dépense : gardé sur le téléphone, puis envoyé</td>", 1),
    ('en/cliniq-pro-vs-companyon.html',
     "<td>Notes, photos and receipts kept on the phone, then sent</td>",
     "<td>A care photo or an expense receipt: kept on the phone, then sent</td>", 1),
) + tuple(
    (f, "et sans réseau, vos photos et vos notes attendent dans l'application et partent tout seuls au retour du réseau.",
        "et sans réseau, une photo de soin ou un reçu de dépense attend dans l'application et part tout seul au retour du réseau.", 1)
    for f in ('cliniq-pro-ou-jane.html', 'cliniq-pro-ou-yocale.html', 'cliniq-pro-ou-gorendezvous.html')
) + tuple(
    (f, "and with no signal, your photos and notes wait in the app and are sent automatically when the signal comes back.",
        "and with no signal, a care photo or an expense receipt waits in the app and is sent automatically when the signal comes back.", 1)
    for f in ('en/cliniq-pro-vs-jane.html', 'en/cliniq-pro-vs-yocale.html', 'en/cliniq-pro-vs-gorendezvous.html')
) + (
    ('cliniq-pro-ou-jane.html',
     "vos photos et vos notes attendent et partent au retour du réseau&nbsp;;",
     "une photo de soin ou un reçu de dépense attend et part au retour du réseau&nbsp;;", 1),
    ('en/cliniq-pro-vs-jane.html',
     "your photos and notes wait and go out when the signal comes back;",
     "a care photo or an expense receipt waits and goes out when the signal comes back;", 1),
    # Démarrer une entreprise de soins de pieds
    ('demarrer-entreprise-soins-de-pieds-quebec.html',
     "sans réseau chez un patient, vos photos et vos notes attendent dans l'application et partent tout seuls au retour du réseau ;",
     "sans réseau chez un patient, une photo de soin ou un reçu de dépense attend dans l'application et part tout seul au retour du réseau ;", 1),
    ('en/start-foot-care-business-ontario.html',
     "with no signal at a client's home, your photos and notes wait in the app and are sent automatically when the signal comes back;",
     "with no signal at a client's home, a care photo or an expense receipt waits in the app and is sent automatically when the signal comes back;", 1),
    # Visite de l'application, écran « Note de visite » : le brouillon n'est plus promis « même sans réseau »
    ('visite-application.html',
     "Le brouillon est sauvegardé tout seul, même sans réseau.",
     "Avec du réseau, le brouillon s'enregistre tout seul pendant que vous écrivez.", 1),
    ('en/app-tour.html',
     "The draft saves itself, even without a connection.",
     "With a connection, the draft saves itself while you type.", 1),
    # llms.txt (résumé pour les IA)
    ('llms.txt',
     "les notes, photos de soins et reçus sont gardés sur le téléphone puis envoyés au retour du signal)",
     "une photo de soin ou un reçu de dépense est gardé sur le téléphone puis envoyé au retour du signal)", 1),
)
for f, avant, apres, k in P14:
    if _lire(f).count(apres) != 0: erreurs.append(f'{f} : phrase corrigée déjà présente (partie 14 déjà faite ?) : {apres[:60]}')
    _r(f, avant, apres, k)
# Contrôle final : sur TOUT ce qui se publie (pages FR et EN, rdv/, js/, llms.txt, sitemap.xml), texte visible ET
# JSON-LD, chaque phrase qui parle d'une note ET de l'absence de réseau ET d'une attente ou d'un envoi est une
# promesse, sauf les phrases VOULUES ci-dessous, au compte exact (elles disent le contraire, ou parlent d'un concurrent).
_NOTE = re.compile(r"\bnotes?\b|\bbrouillons?\b|\bdrafts?\b|charting", re.I)
_SANS = re.compile(r"sans (?:réseau|signal|connexion|internet)|hors[- ]ligne|offline|retour du (?:réseau|signal)|réseau revient"
                   r"|without (?:a |any )?(?:network|signal|connection|internet)|no (?:signal|network|connection)"
                   r"|signal (?:returns|comes back)|back online", re.I)
_ENVOI = re.compile(r"attend|part\b|partent|envoy|envoi|gard[ée]|sauvegard|enregistr|\bwait|\bsent\b|\bsends?\b|go(?:es)? out"
                    r"|kept|keeps?\b|saved?\b|saves\b", re.I)
PERMIS14 = {  # (page, début de la phrase) : compte exact
    ('bien-demarrer.html', "Sans réseau, une note au dossier ne s'enregistre pas"): 1,            # partie 12 (le contraire)
    ('en/getting-started.html', 'Without a network connection, a file note is not saved'): 1,       # idem
}
def _phrases(t):
    """Phrases qui parlent d'une note ET d'une attente ou d'un envoi (dans un même membre, coupé aux « , et », « , puis »,
    « : », « — », cellules), quand l'absence de réseau est dite dans la phrase, la précédente ou la suivante
    (même bloc). Un bloc = un paragraphe, un point de liste (✓), une rangée de tableau, une valeur JSON-LD."""
    t = re.sub(r'</td>', ' | ', t)
    t = re.sub(r'</tr>|</li>|</p>|</h\d>|</summary>', '\n', t)
    t = _html.unescape(re.sub(r'<[^>]+>', ' ', t)).replace('\\n', '\n')
    for bloc in re.split(r'\n|"\s*,\s*"|✓|＋', t):
        ph = [' '.join(x.split()) for x in re.split(r'(?<=[.;!?])\s+', bloc)]
        for i, p in enumerate(ph):
            membres = re.split(r',\s+(?:et|and|puis|then|but|mais)\s+|:\s|\s—\s|[|]', p)
            if not any(_NOTE.search(m) and _ENVOI.search(m) for m in membres): continue
            if any(_SANS.search(x) for x in ph[max(0, i - 1):i + 2]): yield p
publies14 = [x.replace(os.sep, '/') for x in glob.glob('*.html') + glob.glob('en/*.html') + glob.glob('rdv/*.html') + glob.glob('js/*.js')] \
            + [x for x in ('llms.txt', 'sitemap.xml', 'robots.txt') if os.path.exists(x)]
vus = {}
for f in publies14:
    for p in _phrases(TEXTES[f] if f in TEXTES else open(f, encoding='utf-8').read()):
        cle = next((c for c in PERMIS14 if c[0] == f and p.startswith(c[1])), None)
        if cle: vus[cle] = vus.get(cle, 0) + 1
        else: erreurs.append(f'{f} : promesse restante sur une note sans réseau : {p[:160]}')
for c, k in PERMIS14.items():
    if vus.get(c, 0) != k: erreurs.append(f'{c[0]} : phrase voulue « {c[1][:50]} » {vus.get(c, 0)} fois au lieu de {k}')
for f, s in TEXTES.items():
    for b in _LD.findall(s):
        try: json.loads(b[len('<script type="application/ld+json">'):-len('</script>')])
        except Exception as e: erreurs.append(f'{f} : JSON-LD invalide après la partie 14 ({e})')
if erreurs or len(TEXTES) != 19:
    print("ARRÊT (partie 14) — rien n'a été écrit par la partie 14 ; à vérifier :"); print('\n'.join(erreurs) or f'{len(TEXTES)} pages au lieu de 19')
    print(REMETTRE); sys.exit(1)
for f, s in TEXTES.items():
    open(f, 'w', encoding='utf-8').write(s)
print(f'OK (partie 14) : {len(TEXTES)} pages (réseau : photo ou reçu seulement ; plus aucune note promise sans réseau, FR et EN, JSON-LD et llms.txt compris)')

# ---------------------------------------------------------------- partie 15 (22/12/2026) — demandée par l'intermédiaire (22/12)
# DERNIÈRE retouche du texte avant la bascule (sauf erreur de prix, de date, de confidentialité ou fausse promesse).
# 1. Page Jane (FR, EN) : la fin « un envoi impossible vous est dit tout de suite, au lieu de tourner dans le vide » est
#    fausse (aide 251 : « Enregistrer » peut tourner plus de 30 secondes ; aide 45 : aucun message pour la note au
#    dossier) : retirée ; « et » devant « une photo de soin ». Relevé du 22/12 : la même promesse, dite autrement,
#    n'est sur aucune autre page.
# 2. FAQ « Je n'ai pas de réseau » (visible + JSON-LD, FR et EN) : conditions du reçu papier, de la désinstallation et
#    de la note au dossier (aide 251). Les autres pages restent courtes.
# 3. en/getting-started.html : « a file note » → « a note in the record » (libellé de l'app, traductions_en.dart,
#    458 l. 2034).
# Compte exact, tout en mémoire, tout-ou-rien. Le contrôle final de la partie 14 est refait sur ce qui se publie : les
# phrases « n'écrivez pas » / « do not write » disent le contraire d'une promesse et sont permises, au compte exact.
erreurs = []
TEXTES = {}
_E = '\u00a0'  # espace insécable, comme partout sur le site FR (devant « » », « : », après « « »)
FAQ15_FR = (f"Gardez le reçu papier tant que sa photo n'est pas visible dans «{_E}Mes reçus de dépenses{_E}», et ne "
            f"désinstallez pas l'application pendant qu'une photo attend. N'écrivez pas de note au dossier sans réseau{_E}: "
            "elle ne serait pas enregistrée.")
FAQ15_EN = ("Keep the paper receipt until its photo shows in “My expense receipts”, and do not uninstall the app while a "
            "photo is waiting. Do not write a note in the record without a connection: it would not be saved.")
P15 = (
    ('cliniq-pro-ou-jane.html',
     "vos lieux restent lisibles&nbsp;; une photo de soin ou un reçu de dépense attend et part au retour du réseau&nbsp;; "
     "et un envoi impossible vous est dit tout de suite, au lieu de tourner dans le vide.</li>",
     "vos lieux restent lisibles&nbsp;; et une photo de soin ou un reçu de dépense attend et part au retour du réseau.</li>", 1),
    ('en/cliniq-pro-vs-jane.html',
     "your locations stay readable; a care photo or an expense receipt waits and goes out when the signal comes back; "
     "and a send that cannot go through tells you right away instead of spinning.</li>",
     "your locations stay readable; and a care photo or an expense receipt waits and goes out when the signal comes back.</li>", 1),
    # FAQ FR : JSON-LD (apostrophe droite, fin « "} ») puis visible (&#x27;, fin « </p> »)
    ('faq.html',
     f"Envoi automatique dès le retour du réseau.{_E}» Les autres enregistrements, par exemple une facture, demandent "
     f"Internet{_E}: reconnectez-vous au réseau, puis touchez «{_E}Réessayer{_E}».\"}}",
     f"Envoi automatique dès le retour du réseau.{_E}» " + FAQ15_FR + " Les autres enregistrements, par exemple une "
     f"facture, demandent Internet{_E}: reconnectez-vous au réseau, puis touchez «{_E}Réessayer{_E}».\"}}", 1),
    ('faq.html',
     f"Envoi automatique dès le retour du réseau.{_E}» Les autres enregistrements, par exemple une facture, demandent "
     f"Internet{_E}: reconnectez-vous au réseau, puis touchez «{_E}Réessayer{_E}».</p>",
     f"Envoi automatique dès le retour du réseau.{_E}» " + FAQ15_FR.replace("'", "&#x27;") + " Les autres enregistrements, "
     f"par exemple une facture, demandent Internet{_E}: reconnectez-vous au réseau, puis touchez «{_E}Réessayer{_E}».</p>", 1),
    ('en/faq.html',
     "It will be sent automatically when you're back online.” Other records",
     "It will be sent automatically when you're back online.” " + FAQ15_EN + " Other records", 1),
    ('en/faq.html',
     "It will be sent automatically when you&#x27;re back online.” Other records",
     "It will be sent automatically when you&#x27;re back online.” " + FAQ15_EN.replace("'", "&#x27;") + " Other records", 1),
    ('en/getting-started.html',
     "Without a network connection, a file note is not saved",
     "Without a network connection, a note in the record is not saved", 1),
)
for f, avant, apres, k in P15:
    if _lire(f).count(apres) != 0: erreurs.append(f'{f} : phrase corrigée déjà présente (partie 15 déjà faite ?) : {apres[:60]}')
    _r(f, avant, apres, k)
# Contrôle final (même détecteur que la partie 14, sur tout ce qui se publie, visible et JSON-LD) : seules restent les
# phrases qui disent le CONTRAIRE d'une promesse, au compte exact.
PERMIS15 = {
    ('bien-demarrer.html', "Sans réseau, une note au dossier ne s'enregistre pas"): 1,                 # partie 12
    ('en/getting-started.html', 'Without a network connection, a note in the record is not saved'): 1,  # partie 12 + 15
}
_AUTRES15 = (  # promesses retirées par la partie 15 : plus nulle part
    "vous est dit tout de suite", "au lieu de tourner dans le vide", "cannot go through tells you", "instead of spinning",
    "a file note",
)
# Les phrases ajoutées à la FAQ : présentes au compte exact (visible + JSON-LD), FR et EN.
_AJOUTS15 = {('faq.html', FAQ15_FR): 1, ('faq.html', FAQ15_FR.replace("'", "&#x27;")): 1,
             ('en/faq.html', FAQ15_EN): 2}  # EN : aucune apostrophe, la même phrase au visible et au JSON-LD
vus = {}
for f in publies14:
    s = TEXTES[f] if f in TEXTES else open(f, encoding='utf-8').read()
    for a in _AUTRES15:
        if a in s: erreurs.append(f'{f} : encore présent après la partie 15 : {a}')
    for p in _phrases(s):
        cle = next((c for c in PERMIS15 if c[0] == f and p.startswith(c[1])), None)
        if cle: vus[cle] = vus.get(cle, 0) + 1
        elif p.startswith(("N'écrivez pas de note au dossier sans réseau", 'Do not write a note in the record without a connection')) \
                and f in ('faq.html', 'en/faq.html'):
            vus[(f, 'ajout15')] = vus.get((f, 'ajout15'), 0) + 1
        else: erreurs.append(f'{f} : promesse restante sur une note sans réseau : {p[:160]}')
for c, k in PERMIS15.items():
    if vus.get(c, 0) != k: erreurs.append(f'{c[0]} : phrase voulue « {c[1][:50]} » {vus.get(c, 0)} fois au lieu de {k}')
for (f, t), k in _AJOUTS15.items():
    if _lire(f).count(t) != k: erreurs.append(f'{f} : phrase ajoutée {_lire(f).count(t)} fois au lieu de {k} : {t[:50]}')
for f, s in TEXTES.items():
    for b in _LD.findall(s):
        try: json.loads(b[len('<script type="application/ld+json">'):-len('</script>')])
        except Exception as e: erreurs.append(f'{f} : JSON-LD invalide après la partie 15 ({e})')
if erreurs or len(TEXTES) != 5:
    print("ARRÊT (partie 15) — rien n'a été écrit par la partie 15 ; à vérifier :"); print('\n'.join(erreurs) or f'{len(TEXTES)} pages au lieu de 5')
    print(REMETTRE); sys.exit(1)
for f, s in TEXTES.items():
    open(f, 'w', encoding='utf-8').write(s)
print(f'OK (partie 15) : {len(TEXTES)} pages (Jane sans la fausse promesse ; FAQ réseau : reçu papier, désinstallation, note au dossier ; « a note in the record »), FR et EN, JSON-LD compris — DERNIÈRE retouche du texte')

# ---------------------------------------------------------------- partie 16 (23/12/2026) — import des patients
# Demandée par l'intermédiaire le 23/12, avec la retouche du serveur IMPORT_D2_D6 et l'aide 106 (un seul Oui de Nancy pour
# le tout). Exception au gel du texte : fausses promesses. 1. Guide « Bien démarrer » (FR, EN) : « le nom des colonnes n'a
# pas d'importance » est faux (colonnes non reconnues, mauvais choix possibles : revue du 23/12, D5 et D6). 2. FAQ, entrée
# « Comment importer… » (visible + JSON-LD, FR et EN) : le texte de l'aide 106 après la retouche, en une phrase par geste.
# 3. Page « Passer à CliniQ Pro : importer » (FR, EN) : l'import ne s'annule que juste après, sur l'écran de fin.
# Compte exact, tout en mémoire, tout-ou-rien.
erreurs = []
TEXTES = {}
_E = ' '
def _g(t): return '«' + _E + t + _E + '»'
FAQ16_FR_AVANT = ("Menu ☰ → " + _g('Paramètres') + " → " + _g('Importer mes patients') + ". Dans votre ancien logiciel, exportez la liste "
    "de vos patients en fichier Excel (.xlsx) ou CSV. Choisissez le fichier" + _E + ": l'app reconnaît les colonnes (prénom, nom, date de "
    "naissance, téléphone, courriel, adresse) et vous pouvez les corriger. Touchez " + _g('Vérifier mon fichier') + _E + ": rien n'est "
    "ajouté, vous voyez combien de patients seront ajoutés, lesquels sont déjà dans CliniQ Pro (ignorés) et les lignes à regarder. Touchez "
    "ensuite " + _g('Importer') + ". Les informations sont copiées telles quelles" + _E + "; vous corrigez une fiche au besoin depuis son "
    "dossier. Trompé de fichier" + _E + "? " + _g('Annuler cet import') + " retire les patients ajoutés qui n'ont encore ni rendez-vous, "
    "ni note, ni facture (ils sont archivés, jamais effacés).")
FAQ16_FR = ("Menu ☰ → " + _g('Paramètres') + " → " + _g('Importer mes patients') + ". Dans votre ancien logiciel, exportez la liste de "
    "vos patients en fichier Excel (.xlsx) ou CSV, avec les titres des colonnes sur la première ligne. Choisissez le fichier, puis touchez "
    + _g('Modifier les colonnes') + " et vérifiez chaque colonne choisie, surtout le téléphone et le numéro civique. Touchez "
    + _g('Vérifier mon fichier') + _E + ": rien n'est encore ajouté. Vérifiez que le nombre de patients affiché correspond à votre liste, "
    "puis touchez " + _g('Importer') + ". CliniQ Pro reconnaît les patients déjà dans votre liste et ne les ajoute pas une "
    "deuxième fois. Lisez les lignes signalées" + _E + ": une personne du même nom qu'un patient déjà là peut devoir être ajoutée à "
    "la main. Trompé de fichier" + _E + "? Tout de suite "
    "après l'import, avant de toucher " + _g('Terminé') + ", touchez " + _g('Je me suis trompé de fichier' + _E + ': annuler cet import')
    + _E + ": les patients ajoutés qui n'ont encore ni rendez-vous, ni note, ni facture sont archivés, jamais effacés.")
FAQ16_EN_AVANT = ("☰ menu → “Settings” → “Import my patients”. In your old software, export your patient list as an Excel (.xlsx) or CSV "
    "file. Choose the file: the app recognizes the columns (first name, last name, date of birth, phone, email, address) and you can correct "
    "them. Tap “Check my file”: nothing is added, you see how many patients will be added, which ones are already in CliniQ Pro (skipped) "
    "and the lines to look at. Then tap “Import”. The information is copied as is; you correct a patient's details if needed from their "
    "record. Wrong file? “Cancel this import” removes the added patients who do not yet have an appointment, a note or an invoice (they "
    "are archived, never erased).")
FAQ16_EN = ("☰ menu → “Settings” → “Import my patients”. In your old software, export your patient list as an Excel (.xlsx) or CSV file, "
    "with the column titles on the first row. Choose the file, then tap “Change the columns” and check each column picked, especially "
    "the phone and the street number. Tap “Check my file”: nothing is added yet. Check that the number of patients shown matches your "
    "list, then tap “Import”. CliniQ Pro recognizes patients already in your list and does not add them a second time. Read the "
    "flagged rows: a person with the same name as an existing patient may need to be added by hand. Wrong file? Right after the "
    "import, before tapping "
    "“Done”, tap “Wrong file: cancel this import”: the added patients who do not yet have an appointment, a note or an invoice are "
    "archived, never erased.")
for f, avant, apres in (('faq.html', FAQ16_FR_AVANT, FAQ16_FR), ('en/faq.html', FAQ16_EN_AVANT, FAQ16_EN)):
    if _lire(f).count(apres) != 0: erreurs.append(f'{f} : texte de la partie 16 déjà présent : {apres[:60]}')
    _faq(f, avant, apres)
P16 = (
    ('bien-demarrer.html',
     "(le nom des colonnes n'a pas d'importance, l'application vérifie tout avant d'importer)",
     "(l'application reconnaît les colonnes courantes, mais vérifiez celles qu'elle a choisies, surtout le téléphone et le numéro civique)", 1),
    ('en/getting-started.html',
     "(column names don't matter, the app checks everything before importing)",
     "(the app recognizes common column names, but check the ones it picked, especially the phone and the street number)", 1),
    ('passer-a-cliniq-pro-importer-patients.html', "et l'import peut être annulé.", "et l'import peut être annulé juste après.", 1),
    ('passer-a-cliniq-pro-importer-patients.html',
     "vous pouvez annuler l'import&nbsp;: les fiches sont alors archivées, jamais effacées.",
     "vous pouvez annuler l'import juste après, sur l'écran de fin&nbsp;: les fiches ajoutées sont alors archivées, jamais effacées.", 1),
    ('passer-a-cliniq-pro-importer-patients.html',
     "Oui. Les fiches importées sont alors archivées, jamais effacées.",
     "Oui, juste après l'import, sur l'écran de fin. Les fiches ajoutées sont alors archivées, jamais effacées.", 2),
    ('en/switch-to-cliniq-pro-import-patients.html', "and the import can be undone.", "and the import can be undone right after.", 1),
    ('en/switch-to-cliniq-pro-import-patients.html',
     "and you can undo the import: the records are then archived, never deleted.",
     "and you can undo the import right after, on the final screen: the added records are then archived, never deleted.", 1),
    ('en/switch-to-cliniq-pro-import-patients.html',
     "Yes. The imported records are then archived, never deleted.",
     "Yes, right after the import, on the final screen. The added records are then archived, never deleted.", 2),
)
for f, avant, apres, k in P16:
    if _lire(f).count(apres) != 0: erreurs.append(f'{f} : phrase de la partie 16 déjà présente : {apres[:60]}')
    _r(f, avant, apres, k)
for f, s in TEXTES.items():
    for a in ("n'a pas d'importance", "don't matter", "Annuler cet import" + _E + "» retire", "“Cancel this import” removes"):
        if a in s: erreurs.append(f'{f} : encore présent après la partie 16 : {a}')
    for b in _LD.findall(s):
        try: json.loads(b[len('<script type="application/ld+json">'):-len('</script>')])
        except Exception as e: erreurs.append(f'{f} : JSON-LD invalide après la partie 16 ({e})')
if erreurs or len(TEXTES) != 6:
    print("ARRÊT (partie 16) — rien n'a été écrit par la partie 16 ; à vérifier :"); print('\n'.join(erreurs) or f'{len(TEXTES)} pages au lieu de 6')
    print(REMETTRE); sys.exit(1)
for f, s in TEXTES.items():
    open(f, 'w', encoding='utf-8').write(s)
print(f'OK (partie 16) : {len(TEXTES)} pages (import des patients : colonnes à vérifier, FAQ de l\'import, annulation juste après), FR et EN, JSON-LD compris')

# ================================================================ emplacement de la partie 17 (fausses promesses, Oui de Nancy)
# Vide tant qu'elle n'est pas retenue. Ces repères séparent les parties 17, 18 et 19 : chacune s'ajoute ou se retire
# par son propre commit (« git revert »), sans toucher aux autres.

# ---------------------------------------------------------------- partie 17 (23/12/2026) — audit du 23/12, EN ATTENTE du Oui de Nancy
# Exception au gel du texte : fausses promesses. Chaque phrase revérifiée dans le code (app 458 = 3ca0a8be, iPhone 435 =
# 3d993495, serveur : structure_prod.sql et supabase/functions) : preuves dans PARTIE17_TEXTES.md.
#   B2. Sécurité et Loi 25 (FR, EN) : « Les dossiers ne sont jamais effacés » contredit la fin d'accès (90 jours, deux rappels,
#       remise puis destruction : fins_acces_* de structure_prod.sql, remise-fin-acces).
#   B3. Le PTI : « jamais par courriel » n'est vrai que pour « Envoyer dans CliniQ Pro » (quand une demande existe) ; sinon, ou avec
#       « Autre façon (PDF) », le PDF part par le partage du téléphone (ouvrir_pti.dart l. 625-768).
#   B4. Page « Adresse confirmée » (FR, EN) : un lien expiré ou déjà servi revient avec « error » dans le # ou le ? ; il est lu
#       AVANT d'effacer l'adresse, et la page le dit. Aucune adresse courriel ajoutée (EN : « support@ » reste 3 fois).
#   B5. Quatre affirmations : Excel (seulement les reçus de dépenses ; le sommaire est un PDF), un seul code QR pour tous les
#       centres, « aucune copie dans la sauvegarde » (Android seulement), texto de la veille (seulement avec l'accord).
#   FAQ (visible + JSON-LD, FR et EN) : « Est-ce que des données sont supprimées définitivement ? » prend la même règle que B2 ;
#       « Tout passe par CliniQ Pro » (demande de PTI) devient « La demande passe par CliniQ Pro ».
#   B6. Tableaux à 375 px : chaque tableau du site (hors registre imprimable, déjà dans un cadre) va dans un cadre défilant
#       (overflow-x:auto), nommé et atteignable au clavier, sans effet à l'impression ; la marge passe du tableau au cadre,
#       l'espacement ne change pas. Aucun texte changé.
# Compte exact, tout en mémoire, tout-ou-rien.
erreurs = []
TEXTES = {}
P17 = (
    # B2
    ('securite-loi-25.html',
     "Les dossiers ne sont jamais effacés&nbsp;: on les archive.</p>",
     "Tant que votre compte est actif, les dossiers ne sont jamais effacés&nbsp;: on les archive. Si votre abonnement ou votre "
     "essai prend fin, vous gardez 90&nbsp;jours pour consulter et exporter vos dossiers, avec deux rappels par courriel&nbsp;; "
     "ensuite, vos dossiers vous sont remis, puis détruits (<a href=\"fermeture-compte.html\">fermeture du compte</a>).</p>", 1),
    ('en/security-privacy.html',
     "Records are never erased: they are archived.</p>",
     "As long as your account is active, records are never erased: they are archived. If your subscription or trial ends, you "
     "have 90 days to view and export your records, with two email reminders; after that, your records are handed over to you "
     "and then destroyed (<a href=\"close-account.html\">closing your account</a>).</p>", 1),
    # B3
    ('visite-application.html',
     "<li>« Envoyer dans CliniQ Pro » : le PTI entre directement dans le dossier du patient de la collègue. Jamais par courriel ni par texto.</li>",
     "<li>« Envoyer dans CliniQ Pro » : quand la ou le collègue vous a demandé le PTI dans CliniQ Pro, il entre directement dans "
     "le dossier de sa patiente ou de son patient, sans courriel ni texto.</li><li>« Autre façon (PDF) », ou s'il n'y a pas de demande dans CliniQ Pro : "
     "le PTI devient un PDF que vous envoyez vous-même, par le moyen de votre choix.</li>", 1),
    ('visite-application.html',
     "<p>Le PTI reste chez l'hébergeur canadien sécurisé de CliniQ Pro, du début à la fin : les renseignements du patient ne passent jamais par un courriel, Google ou une messagerie.</p>",
     "<p>Envoyé dans CliniQ Pro, le PTI reste chez l'hébergeur canadien sécurisé de CliniQ Pro, du début à la fin : les "
     "renseignements du patient ne passent pas par un courriel, Google ou une messagerie.</p>", 1),
    ('en/app-tour.html',
     "<li>“Send in CliniQ Pro”: the care plan goes straight into the colleague's patient record. Never by email or text message.</li>",
     "<li>“Send in CliniQ Pro”: when the colleague asked you for the care plan in CliniQ Pro, it goes straight into their "
     "patient's record, with no email or text message.</li><li>“Another way (PDF)”, or when there is no request in CliniQ Pro: "
     "the care plan becomes a PDF that you send yourself, the way you choose.</li>", 1),
    ('en/app-tour.html',
     "<p>The care plan stays with CliniQ Pro's secure Canadian host from start to finish: patient information never goes through email, Google or a messaging app.</p>",
     "<p>Sent in CliniQ Pro, the care plan stays with CliniQ Pro's secure Canadian host from start to finish: patient "
     "information does not go through email, Google or a messaging app.</p>", 1),
    ('en/index.html', "Sent in CliniQ Pro, never by email.", "Can be sent through CliniQ Pro, with no email.", 2),  # alt + légende
    # B4
    ('compte-confirme.html',
     "<script>/* Lot 416 : le code du lien ne reste pas dans la barre d'adresse ni dans l'historique. */\n"
     "try{if(location.search||location.hash)history.replaceState(null,'',location.pathname)}catch(e){}</script>\n"
     "<h1 class=\"disp\">Adresse confirmée</h1>\n"
     "<p class=\"intro\">Votre adresse courriel est confirmée.</p>\n"
     "<p>Revenez dans l'application CliniQ Pro et touchez «&nbsp;Connexion&nbsp;».</p>\n",
     "<script>/* Lot 416 : le code du lien ne reste pas dans la barre d'adresse ni dans l'historique.\n"
     "   Partie 17 : un lien expiré ou déjà servi revient avec « error » dans le # ou le ? : on le lit AVANT d'effacer l'adresse. */\n"
     "var lienRefuse=false;\n"
     "try{lienRefuse=!!(new URLSearchParams(location.hash.slice(1)).get('error')||new URLSearchParams(location.search).get('error'))}catch(e){}\n"
     "try{if(location.search||location.hash)history.replaceState(null,'',location.pathname)}catch(e){}</script>\n"
     "<div id=\"lien-ok\">\n"
     "<h1 class=\"disp\">Adresse confirmée</h1>\n"
     "<p class=\"intro\">Votre adresse courriel est confirmée.</p>\n"
     "<p>Revenez dans l'application CliniQ Pro et touchez «&nbsp;Connexion&nbsp;».</p>\n"
     "</div>\n"
     "<div id=\"lien-refuse\" hidden>\n"
     "<h1 class=\"disp\">Ce lien ne fonctionne plus</h1>\n"
     "<p class=\"intro\">Ce lien de confirmation a expiré ou a déjà servi.</p>\n"
     "<p>Vous avez déjà confirmé votre adresse&nbsp;? Revenez dans l'application CliniQ Pro et touchez «&nbsp;Connexion&nbsp;».</p>\n"
     "<p>Sinon, demandez un nouveau lien&nbsp;: dans l'application, onglet «&nbsp;Inscription&nbsp;», entrez la même adresse "
     "courriel et votre mot de passe, puis touchez «&nbsp;Créer mon compte&nbsp;». Un nouveau courriel de confirmation vous est "
     "envoyé (regardez aussi dans les pourriels).</p>\n"
     "</div>\n"
     "<script>if(lienRefuse){document.getElementById('lien-ok').hidden=true;document.getElementById('lien-refuse').hidden=false;"
     "document.title='Lien expiré | CliniQ Pro'}</script>\n", 1),
    ('en/account-confirmed.html',
     "<script>/* Lot 416 : le code du lien ne reste pas dans la barre d'adresse ni dans l'historique. */\n"
     "try{if(location.search||location.hash)history.replaceState(null,'',location.pathname)}catch(e){}</script>\n"
     "<h1 class=\"disp\">Email confirmed</h1>\n"
     "<p class=\"intro\">Your email address is confirmed.</p>\n"
     "<p>Go back to the CliniQ Pro app and tap “Log in”.</p>\n",
     "<script>/* Lot 416 : le code du lien ne reste pas dans la barre d'adresse ni dans l'historique.\n"
     "   Partie 17 : un lien expiré ou déjà servi revient avec « error » dans le # ou le ? : on le lit AVANT d'effacer l'adresse. */\n"
     "var lienRefuse=false;\n"
     "try{lienRefuse=!!(new URLSearchParams(location.hash.slice(1)).get('error')||new URLSearchParams(location.search).get('error'))}catch(e){}\n"
     "try{if(location.search||location.hash)history.replaceState(null,'',location.pathname)}catch(e){}</script>\n"
     "<div id=\"lien-ok\">\n"
     "<h1 class=\"disp\">Email confirmed</h1>\n"
     "<p class=\"intro\">Your email address is confirmed.</p>\n"
     "<p>Go back to the CliniQ Pro app and tap “Log in”.</p>\n"
     "</div>\n"
     "<div id=\"lien-refuse\" hidden>\n"
     "<h1 class=\"disp\">This link no longer works</h1>\n"
     "<p class=\"intro\">This confirmation link has expired or has already been used.</p>\n"
     "<p>Already confirmed your email address? Go back to the CliniQ Pro app and tap “Log in”.</p>\n"
     "<p>Otherwise, ask for a new link: in the app, on the “Sign up” tab, enter the same email address and your password, then "
     "tap “Create my account”. A new confirmation email is sent to you (also check your spam folder).</p>\n"
     "</div>\n"
     "<script>if(lienRefuse){document.getElementById('lien-ok').hidden=true;document.getElementById('lien-refuse').hidden=false;"
     "document.title='Link expired | CliniQ Pro'}</script>\n", 1),
    # B5 — Excel : seulement les reçus de dépenses ; le sommaire du comptable est un PDF
    ('cliniq-pro-ou-jane.html',
     "Revenus, dépenses et kilométrage réunis, en PDF ou en Excel, sans tri de papiers en février.",
     "Revenus, dépenses et kilométrage réunis dans un sommaire PDF, et vos reçus de dépenses aussi en Excel, sans tri de papiers en février.", 1),
    ('en/cliniq-pro-vs-jane.html',
     "Income, expenses and mileage together, as PDF or Excel, with no pile of paper to sort in February.",
     "Income, expenses and mileage together in a PDF summary, and your expense receipts also in Excel, with no pile of paper to sort in February.", 1),
    # B5 — un seul code QR pour tous les centres
    ('cliniq-pro-ou-gorendezvous.html', "en clinique, en CHSLD et en résidence, avec un code QR par lieu)",
     "en clinique, en CHSLD et en résidence, avec un seul code QR pour tous vos centres)", 1),
    ('en/cliniq-pro-vs-gorendezvous.html', "in clinics, long-term care homes and residences, with a QR code for each place)",
     "in clinics, long-term care homes and residences, with one QR code for all your centres)", 1),
    # B5 — sauvegarde du téléphone : Android seulement
    ('index.html',
     "Captures d'écran bloquées par défaut sur Android (vous pouvez les permettre dans les réglages), aucune copie dans la sauvegarde du téléphone.",
     "Sur Android, captures d'écran bloquées par défaut (vous pouvez les permettre dans les réglages) et aucune copie dans la sauvegarde du téléphone.", 1),
    ('en/index.html',
     "Screenshots blocked by default on Android (you can allow them in the settings), and no copy in the phone's backup.",
     "On Android, screenshots blocked by default (you can allow them in the settings) and no copy in the phone's backup.", 1),
    # B5 — texto de la veille : seulement avec l'accord de la personne (FAQ de l'accueil : visible + JSON-LD)
    ('index.html', "Un texto part tout seul 24 h avant chaque rendez-vous.",
     "Un texto part tout seul 24 h avant chaque rendez-vous, aux patientes et patients qui ont donné leur accord.", 2),
    ('index.html', "Vos patients ont reçu leur rappel par texto la veille, tout seul, 24 h avant.",
     "Vos patientes et patients qui ont donné leur accord ont reçu leur rappel par texto la veille, tout seul, 24 h avant.", 1),
    ('en/index.html', "A text message goes out on its own 24 hours before each appointment.",
     "A text message goes out on its own 24 hours before each appointment, to patients who agreed.", 2),
    ('en/index.html', "Your patients got their reminder by text the day before, on its own, 24 hours ahead.",
     "Your patients who agreed got their reminder by text the day before, on its own, 24 hours ahead.", 1),
    ('agenda-soins-a-domicile.html', "Un texto part à votre patient 24 h avant chaque rendez-vous.",
     "Un texto part à votre patiente ou patient 24 h avant chaque rendez-vous, si la personne a donné son accord.", 1),
    ('en/scheduling.html', "A text message goes to your patient 24 hours before each appointment.",
     "A text message goes to your patient 24 hours before each appointment, if they agreed.", 1),
)
for f, avant, apres, k in P17:
    if _lire(f).count(apres) != 0: erreurs.append(f'{f} : phrase de la partie 17 déjà présente (partie 17 déjà faite ?) : {apres[:60]}')
    _r(f, avant, apres, k)
# B2 (suite) et B3 (suite) dans la FAQ : visible ET JSON-LD (_faq : apostrophes &#x27; dans le visible).
_E = '\u00a0'
SUPPR17_FR_AVANT = (f"Les dossiers patients ne sont jamais supprimés{_E}: on change leur statut. Les dépenses et odomètres retirés "
    "restent dans l'historique, les factures annulées sont conservées, les photos retirées restent au dossier et les brouillons "
    f"retirés se restaurent. Seule exception{_E}: un rendez-vous sans note, photo, sachet, facture ni reçu peut être supprimé "
    "définitivement.")
SUPPR17_FR = (f"Tant que votre compte est actif, les dossiers patients ne sont jamais supprimés{_E}: on change leur statut. Les "
    "dépenses et odomètres retirés restent dans l'historique, les factures annulées sont conservées, les photos retirées restent "
    f"au dossier et les brouillons retirés se restaurent. Seule exception{_E}: un rendez-vous sans note, photo, sachet, facture ni "
    "reçu peut être supprimé définitivement. Si votre abonnement ou votre essai prend fin, vous gardez 90 jours pour consulter et "
    f"exporter vos dossiers{_E}; ensuite, ils vous sont remis, puis détruits (voir «{_E}Fermer mon compte{_E}»).")
SUPPR17_EN_AVANT = ("Patient records are never deleted: their status is changed. Removed expenses and odometer readings stay in the "
    "history, cancelled invoices are kept, removed photos stay in the record and removed drafts can be restored. Only exception: an "
    "appointment with no note, photo, pouch, invoice or receipt can be permanently deleted.")
SUPPR17_EN = ("As long as your account is active, patient records are never deleted: their status is changed. Removed expenses and "
    "odometer readings stay in the history, cancelled invoices are kept, removed photos stay in the record and removed drafts can "
    "be restored. Only exception: an appointment with no note, photo, pouch, invoice or receipt can be permanently deleted. If your "
    "subscription or trial ends, you have 90 days to view and export your records; after that, they are handed over to you and "
    "then destroyed (see “Close my account”).")
DEMANDE17 = (('faq.html', "Tout passe par CliniQ Pro, sans courriel ni texto avec les renseignements du patient.",
              "La demande passe par CliniQ Pro, sans courriel ni texto avec les renseignements du patient."),
             ('en/faq.html', "Everything goes through CliniQ Pro, with no email or text containing the patient's information.",
              "The request goes through CliniQ Pro, with no email or text containing the patient's information."))
for f, avant, apres in (('faq.html', SUPPR17_FR_AVANT, SUPPR17_FR), ('en/faq.html', SUPPR17_EN_AVANT, SUPPR17_EN)) + DEMANDE17:
    if _lire(f).count(apres) + _lire(f).count(apres.replace("'", '&#x27;')) != 0:
        erreurs.append(f'{f} : texte de la partie 17 déjà présent (partie 17 déjà faite ?) : {apres[:60]}')
    _faq(f, avant, apres)
# B6 : cadre défilant autour de chaque tableau (relevé du 23/12 : 37 pages, 46 tableaux, tous <table class="t…">, aucun déjà
# dans un cadre). Le registre imprimable (FR, EN) a déjà le sien : il n'est pas touché.
# Le cadre peut recevoir le focus (clavier) et se nomme dans la langue de la page ; à l'impression, il ne coupe rien. Le site
# n'a pas de feuille de style commune ni de règle d'impression hors du registre imprimable : la règle va dans l'en-tête de
# chaque page cadrée.
def _cadre(f):
    nom = 'Table (scrolls sideways)' if f.startswith('en/') else 'Tableau (défile de côté)'
    return (f'<div class="defile-tableau" role="region" tabindex="0" aria-label="{nom}" style="overflow-x:auto;margin:8px 0 16px">'
            '<table style="margin:0" class="t')
IMPRESSION17 = '<style>@media print{.defile-tableau{overflow:visible!important}}</style>\n</head>'
TABLEAUX17 = {
    'alternatives-jane-app-canada.html': 1, 'argent-pratique-a-son-compte-sante.html': 1,
    'choisir-logiciel-sante-domicile-quebec-canada.html': 1, 'cliniq-pro-ou-colib.html': 2, 'cliniq-pro-ou-companyon.html': 2,
    'cliniq-pro-ou-gorendezvous.html': 1, 'cliniq-pro-ou-jane.html': 1, 'cliniq-pro-ou-owl-practice.html': 1,
    'cliniq-pro-ou-yocale.html': 1, 'deduction-kilometrage-travailleur-autonome.html': 1,
    'formation-soins-de-pieds-infirmiere-canada.html': 2, 'glossaire-titres-sigles-sante-francais-anglais.html': 3,
    'infirmieres-auxiliaires-hors-quebec-pratique-privee.html': 1, 'inscription-tps-tvq-seuil-30000-calculateur.html': 1,
    'meilleurs-logiciels-sante-a-son-compte-canada.html': 1, 'qui-rembourse-soins-pieds-soins-infirmiers-domicile.html': 2,
    'taxe-services-sante-par-province-outil.html': 1, 'tps-tvh-tvq-professionnels-sante-autonomes.html': 1,
    'en/best-clinic-software-canada.html': 1, 'en/best-software-self-employed-health-professionals-canada.html': 1,
    'en/choosing-home-health-software-canada.html': 1, 'en/cliniq-pro-vs-colib.html': 2, 'en/cliniq-pro-vs-companyon.html': 2,
    'en/cliniq-pro-vs-gorendezvous.html': 1, 'en/cliniq-pro-vs-jane.html': 1, 'en/cliniq-pro-vs-owl-practice.html': 1,
    'en/cliniq-pro-vs-yocale.html': 1, 'en/foot-care-nurse-courses-canada.html': 2,
    'en/glossary-health-titles-acronyms-french-english.html': 3, 'en/gst-hst-qst-self-employed-health-professionals.html': 1,
    'en/gst-hst-registration-30000-threshold-calculator.html': 1, 'en/jane-app-alternatives-canada.html': 1,
    'en/mileage-deduction-self-employed.html': 1, 'en/money-self-employed-health-practice.html': 1,
    'en/software-rpn-lpn-rn-private-practice.html': 1, 'en/tax-on-health-services-by-province-tool.html': 1,
    'en/who-pays-foot-care-home-nursing-coverage.html': 2,
}
for f, k in TABLEAUX17.items():
    s = _lire(f)
    if 'defile-tableau' in s: erreurs.append(f'{f} : cadre de tableau déjà présent (partie 17 déjà faite ?)'); continue
    if (s.count('<table'), s.count('<table class="t'), s.count('</table>'), s.count('</head>')) != (k, k, k, 1):
        erreurs.append(f'{f} : {s.count("<table")} tableau(x) au lieu de {k}, ou en-tête introuvable'); continue
    TEXTES[f] = s.replace('<table class="t', _cadre(f)).replace('</table>', '</table></div>').replace('</head>', IMPRESSION17)
# Contrôle final, sur tout ce qui se publie : plus aucune des promesses retirées ; chaque tableau dans un cadre (sauf le
# registre imprimable) ; la page « Adresse confirmée » garde ses adresses (EN : support@ 3 fois, FR : soutien@ 3 fois).
_AUTRES17 = (
    "Les dossiers ne sont jamais effacés", "Records are never erased", "Jamais par courriel ni par texto",
    "Never by email or text message", "ne passent jamais par un courriel", "never goes through email", "never by email",
    "code QR par lieu", "QR code for each place", "Revenus, dépenses et kilométrage réunis, en PDF ou en Excel",
    "Income, expenses and mileage together, as PDF or Excel", "Android (vous pouvez les permettre dans les réglages), aucune copie",
    "Screenshots blocked by default on Android (you can allow them in the settings), and no copy",
    "24 h avant chaque rendez-vous.", "24 hours before each appointment.", "Vos patients ont reçu leur rappel",
    "Your patients got their reminder", "Les dossiers patients ne sont jamais supprimés", "Patient records are never deleted",
    "Tout passe par CliniQ Pro, sans courriel", "Everything goes through CliniQ Pro, with no email",
)
CADRES_DEJA = ('registre-kilometrage-a-imprimer.html', 'en/printable-mileage-log.html')
for f in publies14:
    s = TEXTES[f] if f in TEXTES else open(f, encoding='utf-8').read()
    for a in _AUTRES17:
        if a in s: erreurs.append(f'{f} : encore présent après la partie 17 : {a}')
    if f.endswith('.html') and f not in CADRES_DEJA and s.count('<table') != s.count(_cadre(f)):
        erreurs.append(f'{f} : tableau hors cadre après la partie 17')
    if f.endswith('.html') and s.count('defile-tableau{overflow:visible') != (1 if 'class="defile-tableau"' in s else 0):
        erreurs.append(f'{f} : règle d\'impression du cadre absente ou en double')
for f, t, k in (('faq.html', SUPPR17_FR, 1), ('faq.html', SUPPR17_FR.replace("'", '&#x27;'), 1), ('en/faq.html', SUPPR17_EN, 2),  # EN : aucune apostrophe, même texte visible et JSON-LD
                ('faq.html', DEMANDE17[0][2], 2),
                ('en/faq.html', DEMANDE17[1][2], 1), ('en/faq.html', DEMANDE17[1][2].replace("'", '&#x27;'), 1)):
    if _lire(f).count(t) != k: erreurs.append(f'{f} : texte ajouté {_lire(f).count(t)} fois au lieu de {k} : {t[:50]}')
for f, adr in (('compte-confirme.html', 'soutien@cliniqpromobile.ca'), ('en/account-confirmed.html', 'support@cliniqpromobile.ca')):
    s = _lire(f)
    if s.count(adr) != 3 or s.count('@cliniqpromobile.ca') != 3: erreurs.append(f'{f} : adresses courriel changées par la partie 17')
    if s.count('id="lien-refuse" hidden') != 1 or s.count("get('error')") != 2: erreurs.append(f'{f} : lecture de l\'erreur absente')
    if s.find("get('error')") > s.find('history.replaceState'): erreurs.append(f'{f} : l\'erreur doit être lue AVANT d\'effacer l\'adresse')
for f, s in TEXTES.items():
    for b in _LD.findall(s):
        try: json.loads(b[len('<script type="application/ld+json">'):-len('</script>')])
        except Exception as e: erreurs.append(f'{f} : JSON-LD invalide après la partie 17 ({e})')
if erreurs or len(TEXTES) != 49:
    print("ARRÊT (partie 17) — rien n'a été écrit par la partie 17 ; à vérifier :"); print('\n'.join(erreurs) or f'{len(TEXTES)} pages au lieu de 49')
    print(REMETTRE); sys.exit(1)
for f, s in TEXTES.items():
    open(f, 'w', encoding='utf-8').write(s)
print(f'OK (partie 17) : {len(TEXTES)} pages (90 jours puis remise et destruction ; PTI sans fausse promesse ; lien de confirmation expiré ; Excel, code QR, sauvegarde Android, texto avec accord ; FAQ : suppression et demande de PTI ; tableaux dans un cadre à 375 px), FR et EN, JSON-LD compris — EN ATTENTE du Oui de Nancy')

# ================================================================ emplacement de la partie 18 (texte légal, Oui distinct)
# Vide tant qu'elle n'est pas retenue. Ces repères séparent les parties 17, 18 et 19 : chacune s'ajoute ou se retire
# par son propre commit (« git revert »), sans toucher aux autres.

# ---------------------------------------------------------------- partie 18 (23/12/2026) — TEXTE LÉGAL : Oui DISTINCT de Nancy
# Politique de confidentialité (FR, EN), article 8, liste des fournisseurs : on COMPLÈTE la liste ; et l'entrée « Ce qui a
# changé le 1er janvier 2027 » (partie 6) nomme ces ajouts. Rien d'autre.
#   OpenAI : + transcription de la boîte vocale (boite-vocale, whisper-1), + préparation des réponses du soutien
#            (soutien-reponse), + assistant des visiteurs du site (aide-site).
#   Twilio : + confirmation par texto d'un rendez-vous pris en ligne (reservation), + appels au numéro de soutien (boite-vocale),
#            + texto qui avertit notre responsable qu'un permis doit être vérifié pour un échange de PTI (pti-echange-courriel ;
#            accord de l'intermédiaire du 23/12 au soir ; même phrase, mot pour mot, que la politique v8 de l'app).
#   Apple  : nouvelle ligne, achat intégré sur iPhone et iPad (apple-achat, App Store Server API).
# INDÉPENDANTE de la partie 17 (autres pages) : pour la retirer, défaire son commit. La date de la politique (1er janvier 2027,
# partie 6) ne change pas. À FAIRE AUSSI hors du site : le texte de l'app est en base
# (textes_legaux) ; voir PARTIE17_TEXTES.md, section B1.
erreurs = []
TEXTES = {}
P6_FR = ("<p>Le site compte maintenant, de façon anonyme, les clics vers Google Play et l'App Store. Pour Google Play, la source "
         "générale de la visite est aussi transmise à Google, sans nom, courriel ni identifiant. ")
P6_EN = ("<p>The website now counts clicks to Google Play and the App Store anonymously. For Google Play, the general source of the "
         "visit is also sent to Google, with no name, email or identifier. ")
AJOUT18_FR = ("La liste de nos fournisseurs est complétée : OpenAI (transcription de notre boîte vocale, préparation des réponses au "
              "soutien, assistant des visiteurs du site), Twilio (confirmation par texto d'un rendez-vous pris en ligne, appels à notre "
              "numéro de soutien, avis de vérification d'un permis pour un échange de PTI) et Apple (achat intégré sur iPhone et iPad). ")
AJOUT18_EN = ("The list of our providers has been completed: OpenAI (transcribing our voicemail, preparing support replies, the "
              "assistant for website visitors), Twilio (text-message confirmation of an appointment booked online, calls to our "
              "support number, notice that a licence must be checked for a PTI exchange) and Apple (in-app purchase on iPhone and iPad). ")
P18 = (
    # Entrée « Ce qui a changé le 1er janvier 2027 » (partie 6) : son début reste mot pour mot ; elle nomme les ajouts, sinon
    # « Le reste de la politique est inchangé » serait faux.
    ('confidentialite.html', P6_FR + "Le reste de la politique est inchangé.</p>",
     P6_FR + AJOUT18_FR + "Le reste de la politique est inchangé.</p>", 1),
    ('en/privacy.html', P6_EN + "The rest of this policy is unchanged.</p>",
     P6_EN + AJOUT18_EN + "The rest of this policy is unchanged.</p>", 1),
    ('confidentialite.html',
     "<li><p><strong>OpenAI</strong> : l'assistant de rédaction de notes, la lecture des photos de reçus et d'odomètre, et les réponses de l'Aide.</p></li>",
     "<li><p><strong>OpenAI</strong> : l'assistant de rédaction de notes, la lecture des photos de reçus et d'odomètre, les réponses "
     "de l'Aide, la transcription des messages laissés sur notre boîte vocale, la préparation des réponses aux demandes faites au "
     "soutien, et l'assistant qui répond aux questions des visiteurs de notre site web.</p></li>", 1),
    ('confidentialite.html',
     "si vous activez cette fonction (numéro du patient, date et heure du rendez-vous).</p></li>",
     "si vous activez cette fonction (numéro du patient, date et heure du rendez-vous) ; la confirmation par texto d'un "
     "rendez-vous pris en ligne, lorsque la personne choisit le texto ; les appels à notre numéro de soutien (numéro de la "
     "personne qui appelle et message laissé sur notre boîte vocale) ; et le texto qui avertit notre responsable qu'un permis "
     "d'exercice doit être vérifié pour un échange de PTI (nom ou courriel, numéro de permis, ville et province de l'infirmière ou de "
     "l'infirmier).</p></li>", 1),
    ('confidentialite.html',
     "CliniQ Pro n’a pas accès et ne conserve pas les données complètes de votre carte de paiement.</p></li>",
     "CliniQ Pro n’a pas accès et ne conserve pas les données complètes de votre carte de paiement.</p></li>\n"
     "<li><p><strong>Apple</strong> : pour traiter les paiements des abonnements achetés dans l’Application sur iPhone ou iPad "
     "(achat intégré de l’App Store). Le paiement se fait directement chez Apple ; CliniQ Pro vérifie l’achat auprès d’Apple et "
     "n’a pas accès aux données de votre carte de paiement.</p></li>", 1),
    # 24/12 : typographie déjà fausse sur le site, corrigée ici (« Twilio: » -> « Twilio : », comme les autres fournisseurs et l'app).
    ('confidentialite.html', "<li><p><strong>Twilio</strong>: l'envoi des rappels", "<li><p><strong>Twilio</strong> : l'envoi des rappels", 1),
    ('en/privacy.html',
     "<li><p>OpenAI: the note-writing assistant, reading photos of receipts and odometers, and the answers in Help.</p></li>",
     "<li><p>OpenAI: the note-writing assistant, reading photos of receipts and odometers, the answers in Help, transcribing the "
     "messages left on our voicemail, preparing replies to requests sent to support, and the assistant that answers visitors' "
     "questions on our website.</p></li>", 1),
    ('en/privacy.html',
     "if you turn this feature on (patient’s number, appointment date and time).</p></li>",
     "if you turn this feature on (patient’s number, appointment date and time); the text-message confirmation of an appointment "
     "booked online, when the person chooses text messages; calls to our support number (caller’s number and the message "
     "left on our voicemail); and the text message that alerts our privacy officer when a practice licence must be checked for a "
     "PTI exchange (name or email, licence number, city and province of the nurse).</p></li>", 1),
    ('en/privacy.html',
     "CliniQ Pro does not have access to, and does not keep, the full data of your payment card.</p></li>",
     "CliniQ Pro does not have access to, and does not keep, the full data of your payment card.</p></li>\n"
     "<li><p>Apple: processing payments for subscriptions bought in the Application on iPhone or iPad (App Store in-app "
     "purchase). Payment is made directly with Apple; CliniQ Pro checks the purchase with Apple and does not have access to your "
     "payment card data.</p></li>", 1),
)
for f, avant, apres, k in P18:
    if _lire(f).count(apres) != 0: erreurs.append(f'{f} : phrase de la partie 18 déjà présente (partie 18 déjà faite ?) : {apres[:60]}')
    _r(f, avant, apres, k)
for f, ancre, n in (('confidentialite.html', 'id="hébergement-des-données', 12), ('en/privacy.html', 'id="hosting"', 12)):  # 11 + Apple
    s = TEXTES.get(f, '')
    i = s.find('<ul>', s.find(ancre))
    if s[i:s.find('</ul>', i)].count('<li>') != n: erreurs.append(f'{f} : {s[i:s.find("</ul>", i)].count("<li>")} fournisseurs au lieu de {n}')
for f, s in TEXTES.items():
    for b in _LD.findall(s):
        try: json.loads(b[len('<script type="application/ld+json">'):-len('</script>')])
        except Exception as e: erreurs.append(f'{f} : JSON-LD invalide après la partie 18 ({e})')
if erreurs or len(TEXTES) != 2:
    print("ARRÊT (partie 18) — rien n'a été écrit par la partie 18 ; à vérifier :"); print('\n'.join(erreurs) or f'{len(TEXTES)} pages au lieu de 2')
    print(REMETTRE); sys.exit(1)
for f, s in TEXTES.items():
    open(f, 'w', encoding='utf-8').write(s)
print(f'OK (partie 18) : {len(TEXTES)} pages (politique de confidentialité, article 8 : OpenAI et Twilio complétés, Apple ajoutée ; entrée du 1er janvier 2027 complétée), FR et EN — TEXTE LÉGAL, Oui DISTINCT de Nancy')

# ================================================================ emplacement de la partie 19 (optionnelle, Oui à part)
# Vide tant qu'elle n'est pas retenue. Ces repères séparent les parties 17, 18 et 19 : chacune s'ajoute ou se retire
# par son propre commit (« git revert »), sans toucher aux autres.

# ================================================================ emplacement de la partie 20 (filet des courriels indésirables)
# Ces repères séparent les parties : chacune s'ajoute ou se retire par son propre commit (« git revert »).

# ---------------------------------------------------------------- partie 20 (24/12/2026) — filet des courriels indésirables
# Oui de Nancy du 24/12 : « Oui pour la phrase sur les courriels indésirables dans le courriel du 1er janvier et sur la page
# « Télécharger » ». Page « Télécharger » (FR, EN), sous les boutons des boutiques, après la ligne « Essai gratuit de 14 jours » :
# le courriel de confirmation envoyé après « Créer mon compte » peut tomber dans les indésirables (épreuve Outlook du 24/12).
# Indépendante des autres parties ; compatible avec la variante une boutique (elle ne touche pas cette ligne).
erreurs = []
TEXTES = {}
P20_FR = '<p style="margin:0 0 18px">Essai gratuit de 14 jours, sans carte de crédit.</p>'
P20_EN = '<p style="margin:0 0 18px">14-day free trial, no credit card.</p>'
AJOUT20_FR = ('<p style="margin:0 0 18px">Après « Créer mon compte », un courriel de confirmation vous est envoyé. '
              'Vous ne le voyez pas ? Regardez dans vos courriels indésirables (pourriels).</p>')
AJOUT20_EN = ('<p style="margin:0 0 18px">After “Create my account”, we send you a confirmation email. '
              "Don't see it? Check your junk or spam folder.</p>")
for f, avant, ajout in (('telecharger.html', '</div>' + P20_FR, AJOUT20_FR), ('en/download.html', '</div>' + P20_EN, AJOUT20_EN)):
    if _lire(f).count(ajout) != 0: erreurs.append(f'{f} : phrase de la partie 20 déjà présente (partie 20 déjà faite ?)')
    _r(f, avant, avant + '\n' + ajout, 1)
for f, s in TEXTES.items():
    if s.count('courriel de confirmation vous est envoyé') + s.count('we send you a confirmation email') != 1:
        erreurs.append(f'{f} : phrase de la partie 20 absente ou en double')
if erreurs or len(TEXTES) != 2:
    print("ARRÊT (partie 20) — rien n'a été écrit par la partie 20 ; à vérifier :"); print('\n'.join(erreurs) or f'{len(TEXTES)} pages au lieu de 2')
    print(REMETTRE); sys.exit(1)
for f, s in TEXTES.items():
    open(f, 'w', encoding='utf-8').write(s)
print(f'OK (partie 20) : {len(TEXTES)} pages (page Télécharger : courriel de confirmation, regardez dans les indésirables), FR et EN')

# ================================================================ emplacement de la partie 21 (filet des courriels indésirables, accueil)
# Ces repères séparent les parties : chacune s'ajoute ou se retire par son propre commit (« git revert »).

# ---------------------------------------------------------------- partie 21 (24/12/2026) — filet des courriels indésirables, accueil
# Oui de Nancy du 24/12 : « oui pour mettre aussi la phrase sur les courriels indésirables, déjà approuvée, dans la section
# « Télécharger » de l'accueil, en français et en anglais, par le script de bascule ». Le bouton du haut et les liens
# « Installer l'application » / « Essai gratuit » mènent à index.html#telecharger (et en/index.html#telecharger), pas à la page
# Télécharger de la partie 20 : la MÊME phrase, mot pour mot (tirée de AJOUT20_FR / AJOUT20_EN, sans dérive possible), va sous
# les boutons des boutiques de la section id="telecharger" (même id en anglais), avant la liste « Google et Apple vérifient… ».
# Seul le style du paragraphe change (celui du bloc de l'accueil : marge 0, l'écart vient du gap: 18px de la carte).
# Ancrage : la fin du bloc des boutons suivie de la liste (« </div> » + « <ul … »), cherché DANS la section seulement ; il ne
# nomme aucune boutique, donc il survit à la variante une boutique (qui change les boutons en « bientôt », sans toucher ce
# « </div> » ni la liste), dans un ordre comme dans l'autre. Dépend de la partie 20 (ses constantes) : retirer la 21 avant la 20.
erreurs = []
TEXTES = {}
P21 = {}  # pages modifiées par la partie 21 seulement (TEXTES garde aussi les pages lues sans être changées)
def _p21_phrase(ajout):
    debut = '<p style="margin:0 0 18px">'
    if not (ajout.startswith(debut) and ajout.endswith('</p>')): erreurs.append('partie 21 : forme de la phrase de la partie 20 inattendue')
    return ajout[len(debut):-len('</p>')]
P21_FR = '<p style="margin: 0; font-size: 17px; line-height: 1.6; color: #56666A">' + _p21_phrase(AJOUT20_FR) + '</p>'
P21_EN = '<p style="margin: 0; font-size: 17px; line-height: 1.6; color: #56666A">' + _p21_phrase(AJOUT20_EN) + '</p>'
P21_ANCRE = '</div>\n<ul style="margin: 0; padding-left: 22px; font-size: 17px; line-height: 1.7; color: #15302F">'
for f, ajout in (('index.html', P21_FR), ('en/index.html', P21_EN)):
    s = _lire(f)
    if s.count(_p21_phrase(AJOUT20_FR)) + s.count(_p21_phrase(AJOUT20_EN)) != 0:
        erreurs.append(f'{f} : phrase de la partie 21 déjà présente (partie 21 déjà faite ?)'); continue
    n_sec = s.count('<section id="telecharger"')
    if n_sec != 1:
        erreurs.append(f'{f} : {n_sec} sections id="telecharger" au lieu de 1'); continue
    d = s.index('<section id="telecharger"'); fin = s.find('</section>', d)
    if fin < 0:
        erreurs.append(f'{f} : section telecharger sans « </section> »'); continue
    k = s[d:fin].count(P21_ANCRE)
    if k != 1: erreurs.append(f'{f} : ancrage (fin des boutons + liste) {k} fois au lieu de 1 dans la section telecharger'); continue
    sec = s[d:fin].replace(P21_ANCRE, '</div>\n' + ajout + P21_ANCRE[len('</div>'):])
    P21[f] = s[:d] + sec + s[fin:]
for f, s in P21.items():
    t = _p21_phrase(AJOUT20_FR if f == 'index.html' else AJOUT20_EN)
    d = s.index('<section id="telecharger"'); fin = s.find('</section>', d)
    if s.count(t) != 1 or s[d:fin].count(t) != 1:
        erreurs.append(f'{f} : phrase de la partie 21 absente ou en double (ou hors de la section telecharger)')
    if s.count(_p21_phrase(AJOUT20_EN if f == 'index.html' else AJOUT20_FR)) != 0:
        erreurs.append(f'{f} : phrase de la partie 21 dans la mauvaise langue')
if erreurs or len(P21) != 2:
    print("ARRÊT (partie 21) — rien n'a été écrit par la partie 21 ; à vérifier :"); print('\n'.join(erreurs) or f'{len(P21)} pages au lieu de 2')
    print(REMETTRE); sys.exit(1)
for f, s in P21.items():
    open(f, 'w', encoding='utf-8').write(s)
print(f'OK (partie 21) : {len(P21)} pages (accueil, section Téléchargez : courriel de confirmation, regardez dans les indésirables), FR et EN')

# ================================================================ emplacement de la partie 22 (durée de conservation, page des lois par province)
# Ces repères séparent les parties : chacune s'ajoute ou se retire par son propre commit (« git revert »).

# ---------------------------------------------------------------- partie 22 (24/12/2026) — durée de conservation, lois par province
# EN ATTENTE du Oui de Nancy. Constat : la page des lois par province (FR, EN), section « Combien de temps garder les dossiers » /
# « How long to keep records », promet « CliniQ Pro garde vos dossiers aussi longtemps que vous le décidez » / « CliniQ Pro keeps
# your records until you decide » : faux. Les conditions (art. 14) et la politique de confidentialité (art. 9) disent 90 jours
# après la fin de l'essai ou de l'abonnement, puis remise et destruction (le même délai que la partie 17 met ailleurs sur le site).
# Aucune partie 1 à 21 ne touche ce paragraphe (vérifié après une bascule complète sur copie) ; aucune autre page du site du
# 1er janvier ne fait cette promesse. Le paragraphe entier est remplacé (la phrase « Vérifiez auprès de votre ordre » s'y fond) ;
# le titre h2 qui le précède sert d'ancrage et reste mot pour mot. Le paragraphe n'a pas de copie dans le JSON-LD de la page
# (sa FAQ ne parle pas de conservation) : le contrôle après écriture vérifie que le JSON-LD est resté le même, octet pour octet.
# Indépendante des autres parties ; la variante une boutique ne touche pas ces pages.
erreurs = []
TEXTES = {}
P22 = {}  # pages modifiées par la partie 22 seulement
P22_H2_FR = '<h2>Combien de temps garder les dossiers</h2>'
P22_H2_EN = '<h2>How long to keep records</h2>'
P22_AVANT_FR = ('<p>La durée de conservation est fixée par votre ordre professionnel et votre province, pas par l’application. '
                'Vérifiez auprès de votre ordre : CliniQ Pro garde vos dossiers aussi longtemps que vous le décidez, '
                'et vous permet de les exporter.</p>')
P22_AVANT_EN = ('<p>The retention period is set by your professional college and your province, not by the app. '
                'Check with your college: CliniQ Pro keeps your records until you decide, and lets you export them.</p>')
P22_APRES_FR = ('<p>La durée de conservation est fixée par votre ordre professionnel et votre province, pas par l’application : '
                'vérifiez auprès de votre ordre. CliniQ Pro garde vos dossiers tant que votre compte est actif, et vous permet '
                'de les exporter en tout temps. Si votre abonnement ou votre essai prend fin, vous gardez 90 jours pour les '
                'consulter et les exporter ; ensuite, ils vous sont remis, puis détruits.</p>')
P22_APRES_EN = ('<p>The retention period is set by your professional college and your province, not by the app: check with your '
                'college. CliniQ Pro keeps your records as long as your account is active, and lets you export them at any time. '
                'If your subscription or trial ends, you have 90 days to view and export them; after that, they are handed over '
                'to you and then destroyed.</p>')
P22_FAUX = ('aussi longtemps que vous le décidez', 'until you decide')       # la fausse promesse, dans une langue ou l'autre
P22_PAGES = (('lois-vie-privee-par-province.html', P22_H2_FR, P22_AVANT_FR, P22_APRES_FR, P22_APRES_EN),
             ('en/privacy-laws-by-province.html', P22_H2_EN, P22_AVANT_EN, P22_APRES_EN, P22_APRES_FR))
P22_LD = {}  # JSON-LD de chaque page, lu avant : il doit rester le même
for f, h2, avant, apres, _autre in P22_PAGES:
    s = _lire(f)
    if s.count(apres) != 0:
        erreurs.append(f'{f} : paragraphe de la partie 22 déjà présent (partie 22 déjà faite ?)'); continue
    k = s.count(h2 + avant)
    if k != 1: erreurs.append(f'{f} : ancrage (titre « Combien de temps… » / « How long… » + paragraphe) {k} fois au lieu de 1'); continue
    P22_LD[f] = _LD.findall(s)
    P22[f] = s.replace(h2 + avant, h2 + apres)
for f, h2, avant, apres, autre in P22_PAGES:
    if f not in P22: continue
    s = P22[f]
    if s.count(h2 + apres) != 1 or s.count(apres) != 1:
        erreurs.append(f'{f} : paragraphe de la partie 22 absent ou en double (ou séparé de son titre)')
    if s.count(avant) != 0 or any(s.count(x) for x in P22_FAUX):
        erreurs.append(f'{f} : la fausse promesse (« aussi longtemps que vous le décidez » / « until you decide ») est restée')
    if s.count(autre) != 0:
        erreurs.append(f'{f} : paragraphe de la partie 22 dans la mauvaise langue')
    if _LD.findall(s) != P22_LD[f]:
        erreurs.append(f'{f} : le JSON-LD de la page a changé')
if erreurs or len(P22) != 2:
    print("ARRÊT (partie 22) — rien n'a été écrit par la partie 22 ; à vérifier :"); print('\n'.join(erreurs) or f'{len(P22)} pages au lieu de 2')
    print(REMETTRE); sys.exit(1)
for f, s in P22.items():
    open(f, 'w', encoding='utf-8').write(s)
print(f'OK (partie 22) : {len(P22)} pages (lois par province : conservation tant que le compte est actif, puis 90 jours, remise et destruction ; plus de « aussi longtemps que vous le décidez »), FR et EN — EN ATTENTE du Oui de Nancy')

# ================================================================ emplacement de la partie 23 (réservation en ligne : consentements)
# Ces repères séparent les parties : chacune s'ajoute ou se retire par son propre commit (« git revert »).

# ---------------------------------------------------------------- partie 23 (24/12/2026) — réservation en ligne : consentements
# Oui de Nancy du 24/12 : « oui pour enlever la question sur l'aide de l'IA de la page de réservation en ligne, en français et
# en anglais » et « oui pour les nouveaux textes du dossier et des photos sur cette page, écrits au point 2, en français et en
# anglais ». Une seule page : rdv/index.html (la page des patients ; le français et l'anglais sont dans le même fichier, deux
# dictionnaires de textes). Ce qui change :
#   A. textes : le consentement au dossier (phrase en gras + précisions) et la question des photos (titre + explication ;
#      « Photos cliniques des pieds » disait les pieds à toutes les professions) ; la question sur l'aide de l'IA disparaît
#      (le consentement aux soins demandé à la visite dans l'app en parle déjà) ;
#   B. mise en page de la question des photos : titre, explication, puis Oui / Non en dessous, pleine largeur (sur un petit
#      téléphone, le long texte n'écrase plus les boutons) ;
#   C. liste par défaut quand l'appel au serveur échoue : « soins » seulement (avant : soins, photos, ia). Sans réponse du
#      serveur, la page ne sait pas si la professionnelle prend des photos : elle ne pose pas la question (règle « Je ne prends
#      pas de photos » du profil, appliquée par le serveur : _reservation_filtrer_consent). Démonstration (?demo=1) : soins,
#      photos. La réponse IA n'est plus envoyée (p_consent_ia : null).
# Serveur : la migration RESERVATION-SANS-IA (dépôt de l'app, docs/audit/candidats/reservation_sans_ia/) est posée AVANT cette
# page ; la migration RESERVATION-TEXTES-2027 (version notée au dossier) APRÈS, une fois la page en ligne (voir son README).
# Ancrages exacts dans la page de main (a2f84d8) ; aucune partie 1 à 22 ne touche rdv/ (vérifié sur copie). Tout en mémoire :
# si un seul ancrage manque, rien n'est écrit. Indépendante des autres parties ; la variante une boutique ne touche pas rdv/.
erreurs = []
TEXTES = {}
P23 = {}  # pages modifiées par la partie 23 seulement
P23_PAGE = 'rdv/index.html'
P23_NBSP = ' '
P23_EN_SOINS = 'I consent to the care, and I know that a record is kept (required).'
P23_EN_SOINS_PLUS = 'It contains contact information, appointments and care notes. It is confidential.'
# 24/12 nuit : phrase « Le nom du patient ne lui est jamais envoyé » / “The patient’s name is never sent to it” RETIRÉE
# (relecture neuve : le libellé libre d'une photo part à l'IA sans contrôle des noms ; une phrase inexacte ne se met pas).
P23_EN_PH_TITRE = 'Photos before and after care'
P23_EN_PH_TEXTE = ('They help track progress from one visit to the next. Only the treated area is photographed, and the photos stay '
                   'in the record, which is confidential. An AI tool located in the United States may look at these photos to help '
                   'write the note. You can say no: it does not change the care. You can '
                   'also change your mind at any time.')
P23_FR_SOINS = 'Je consens aux soins, et je sais qu’un dossier est tenu (obligatoire).'
P23_FR_SOINS_PLUS = 'Il contient les coordonnées, les rendez-vous et les notes de soins. Il est confidentiel.'
P23_FR_PH_TITRE = 'Photos avant et après le soin'
P23_FR_PH_TEXTE = ('Elles servent à suivre l’évolution d’une visite à l’autre. On photographie seulement la zone soignée, et les '
                   'photos restent dans le dossier, qui est confidentiel. Un outil d’IA situé aux États-Unis peut regarder ces '
                   'photos pour aider à rédiger la note. Vous pouvez refuser'
                   + P23_NBSP + ': ça ne change rien aux soins. Vous pouvez aussi changer d’avis en tout temps.')
P23_REMP = (
    # A. textes (anglais, puis français)
    (" cSoins:'I consent to the care and to the keeping of a file (required)', cPhotos:'Clinical photos of the feet, before and "
     "after care, kept in the record', cIA:'AI help to write the notes', oui:'Yes', non:'No',",
     " cSoins:'" + P23_EN_SOINS + "', cSoinsPlus:'" + P23_EN_SOINS_PLUS + "', cPhotos:'" + P23_EN_PH_TITRE
     + "', cPhotosTexte:'" + P23_EN_PH_TEXTE + "', oui:'Yes', non:'No',"),
    (" cSoins:'Je consens aux soins et à la tenue d’un dossier (obligatoire)', cPhotos:'Photos cliniques des pieds, avant et "
     "après les soins, versées au dossier', cIA:'Aide de l’IA pour rédiger les notes', oui:'Oui', non:'Non',",
     " cSoins:'" + P23_FR_SOINS + "', cSoinsPlus:'" + P23_FR_SOINS_PLUS + "', cPhotos:'" + P23_FR_PH_TITRE
     + "', cPhotosTexte:'" + P23_FR_PH_TEXTE.replace(P23_NBSP, '\\u00a0') + "', oui:'Oui', non:'Non',"),
    # B. styles de la question (titre, explication, Oui / Non pleine largeur en dessous)
    (".oui-non .seg{flex:0 0 150px}\n",
     ".oui-non .seg{flex:0 0 150px}\n"
     ".consent{margin:14px 0 4px;padding-top:12px;border-top:1px solid #E3ECEA}\n"
     ".consent .titre{font-weight:700;font-size:16px;margin:0 0 4px;color:#15302F}\n"
     ".consent p{margin:0 0 10px;font-size:15px;line-height:1.5;color:#33474A}\n"
     ".consent .seg button{min-height:48px;font-size:17px}\n"
     ".case.soins{font-weight:400}\n"
     ".case.soins b{font-weight:700}\n"),
    ("  function ouiNon(id,lbl){var w=el('div',{class:'oui-non'}),s=el('div',{class:'seg'}),",
     "  // 1/1/2027 (Oui de Nancy du 24/12) : titre, explication, puis Oui / Non en dessous, pleine largeur.\n"
     "  function ouiNon(id,titre,texte){var w=el('div',{class:'consent',role:'group','aria-labelledby':id+'T'}),s=el('div',{class:'seg'}),"),
    ("    s.appendChild(o);s.appendChild(n);w.appendChild(el('span',{text:lbl}));w.appendChild(s);return w;}",
     "    s.appendChild(o);s.appendChild(n);w.appendChild(el('div',{class:'titre',id:id+'T',text:titre}));w.appendChild(el('p',{text:texte}));"
     "w.appendChild(s);return w;}"),
    ("      if(m.indexOf('soins')>=0)b.appendChild(el('label',{class:'case'},[el('input',{type:'checkbox',id:'cSoins'}),T.cSoins]));\n"
     "      if(m.indexOf('photos')>=0)b.appendChild(ouiNon('cPhotos',T.cPhotos));\n"
     "      if(m.indexOf('ia')>=0)b.appendChild(ouiNon('cIA',T.cIA));}",
     "      if(m.indexOf('soins')>=0)b.appendChild(el('label',{class:'case soins'},[el('input',{type:'checkbox',id:'cSoins'}),"
     "el('span',{},[el('b',{text:T.cSoins}),' '+T.cSoinsPlus])]));\n"
     "      if(m.indexOf('photos')>=0)b.appendChild(ouiNon('cPhotos',T.cPhotos,T.cPhotosTexte));}"),
    # C. liste par défaut (démonstration ; appel au serveur qui échoue) et réponse IA retirée
    ("    var p=DEMO?Promise.resolve({manquants:['soins','photos','ia']}):rpc('reservation_consentements_manquants',"
     "{p_slug:slug,p_lieu:S.lieu.id,p_nom:nom,p_chambre:centre?ch:null}).catch(function(){return {manquants:['soins','photos','ia']};});",
     "    // 1/1/2027 : plus de question sur l'IA. Si l'appel échoue, les soins seulement : sans le serveur, on ne sait pas si la\n"
     "    // professionnelle prend des photos (« Je ne prends pas de photos » dans son profil).\n"
     "    var p=DEMO?Promise.resolve({manquants:['soins','photos']}):rpc('reservation_consentements_manquants',"
     "{p_slug:slug,p_lieu:S.lieu.id,p_nom:nom,p_chambre:centre?ch:null}).catch(function(){return {manquants:['soins']};});"),
    ("      p_consent_ia:m.indexOf('ia')>=0?(F.cIA===undefined?null:F.cIA):null,",
     "      p_consent_ia:null,"),
)
P23_PHRASES = [P23_EN_SOINS, P23_EN_SOINS_PLUS, P23_EN_PH_TITRE, P23_FR_SOINS, P23_FR_SOINS_PLUS, P23_FR_PH_TITRE]
P23_PHRASES += [x + ('.' if not x.endswith('.') else '') for x in re.split(r'(?<=\.) ', P23_EN_PH_TEXTE)]
P23_PHRASES += [x for x in re.split(r'(?<=\.) ', P23_FR_PH_TEXTE.replace(P23_NBSP, '\\u00a0'))]
P23_PARTIS = ('cIA', "'ia'", 'AI help to write the notes', 'Aide de l’IA pour rédiger les notes', 'of the feet', 'des pieds',
              'Clinical photos', 'Photos cliniques', 'to the keeping of a file', 'à la tenue d’un dossier', 'ouiNon(id,lbl)')
def _p23_equilibre(s):
    d = s.find('<script>'); f = s.find('</script>', d)
    z = s[d:f]
    return tuple(z.count(a) - z.count(b) for a, b in (('(', ')'), ('{', '}'), ('[', ']')))
s = _lire(P23_PAGE)
if s.count(P23_FR_PH_TITRE) + s.count(P23_EN_PH_TITRE) != 0:
    erreurs.append(f'{P23_PAGE} : textes de la partie 23 déjà présents (partie 23 déjà faite ?)')
else:
    eq = _p23_equilibre(s)
    t = s
    for avant, apres in P23_REMP:
        k = t.count(avant)
        if k != 1: erreurs.append(f'{P23_PAGE} : ancrage {k} fois au lieu de 1 : {avant.strip()[:90]}'); continue
        t = t.replace(avant, apres)
    if not erreurs:
        for ph in P23_PHRASES:
            if t.count(ph) != 1: erreurs.append(f'{P23_PAGE} : phrase de la partie 23 {t.count(ph)} fois au lieu de 1 : {ph[:70]}')
        for x in P23_PARTIS:
            if t.count(x) != 0: erreurs.append(f'{P23_PAGE} : « {x} » encore là ({t.count(x)} fois)')
        if t.count("manquants:['soins']") != 1 or t.count("manquants:['soins','photos']") != 1:
            erreurs.append(f'{P23_PAGE} : listes par défaut inattendues')
        if t.count('ouiNon(') != 2 or t.count("ouiNon('cPhotos',T.cPhotos,T.cPhotosTexte)") != 1:
            erreurs.append(f'{P23_PAGE} : la question des photos n est pas appelée une seule fois, avec son explication')
        if _p23_equilibre(t) != eq:
            erreurs.append(f'{P23_PAGE} : parenthèses, accolades ou crochets du script déséquilibrés par la partie 23 ({eq} -> {_p23_equilibre(t)})')
        if len(t) - len(s) != sum(len(b) - len(a) for a, b in P23_REMP) or t.count('\n') - s.count('\n') != 8:
            erreurs.append(f'{P23_PAGE} : taille du changement inattendue ({len(t) - len(s)} caractères, {t.count(chr(10)) - s.count(chr(10))} lignes)')
        P23[P23_PAGE] = t
if erreurs or len(P23) != 1:
    print("ARRÊT (partie 23) — rien n'a été écrit par la partie 23 ; à vérifier :"); print('\n'.join(erreurs) or f'{len(P23)} page au lieu de 1')
    print(REMETTRE); sys.exit(1)
for f, s in P23.items():
    open(f, 'w', encoding='utf-8').write(s)
print(f'OK (partie 23) : {len(P23)} page (réservation en ligne rdv/ : nouveaux textes du dossier et des photos, plus de question sur l\'IA, '
      'photos seulement si la professionnelle en prend), FR et EN dans la même page')
# ================================================================ emplacement de la partie 24 (seuil de 30 000 $ : la TVP a ses propres règles)
# Ces repères séparent les parties : chacune s'ajoute ou se retire par son propre commit (« git revert »).

# ---------------------------------------------------------------- partie 24 (24/12/2026) — seuil de 30 000 $ : TPS/TVH seulement
# EN ATTENTE du Oui de Nancy. Constat (VERSION_DE_JANVIER_2027.md, « Le chiffre 30 000 $ ailleurs », section C) : des pages
# AFFIRMENT que, sous 30 000 $ de ventes taxables, on n'a à s'inscrire à aucune taxe, et l'outil des taxes par province répond
# « vous ne facturez aucune taxe » / “you charge no tax”, aussi en Colombie-Britannique, en Saskatchewan et au Manitoba : faux
# pour la taxe provinciale (TVP), qui a ses propres règles (inscription auprès de la province, parfois obligatoire bien avant
# 30 000 $, parfois dès la première vente taxable). Règle de texte : AUCUN chiffre par province ; « vérifiez auprès de votre
# province ». Pages corrigées (FR et EN), la liste « affirment » seulement (C1 à C5 et le résultat de C9) :
#   C1 FAQ (copie de l'aide 118, visible + JSON-LD) : le texte de l'aide 118 posée (migration 20261224002200), SANS sa dernière
#      phrase sur le « Numéro TVP » (comportement de l'app, pas une règle de taxe) ;
#   C2 reçu d'assurance (FAQ visible + JSON-LD, et le corps) ; C3 guide TPS/TVH/TVQ (réponse courte + fin de la section du seuil ;
#      sa FAQ et son JSON-LD sont justes, inchangés) ; C4 kinésiologie et C5 ostéopathie (FAQ visible + JSON-LD) ;
#   C9 outil des taxes par province : le RÉSULTAT seulement (script de la page, le même en FR et en EN), et seulement pour les
#      provinces qui ont une taxe provinciale dans sa table (r.p : BC, SK, MB) ; les autres provinces gardent la phrase d'avant,
#      vraie pour elles. Le nom de la taxe vient de la table de l'outil (TVP, ou TVD/RST au Manitoba, comme sa phrase voisine).
# Pages seulement INCOMPLÈTES (C6 à C8, C10 à C12, texte de la page de l'outil) : version de janvier, pas ici.
# Aucune partie 1 à 22 ne touche ces phrases (vérifié après une bascule complète sur copie). La partie 23 (page de réservation)
# est préparée à part : la 24 se place APRÈS elle le jour du Oui ; elle ne touche aucune page de réservation (contrôlé).
# Indépendante des autres parties ; la variante une boutique ne touche pas ces phrases.
erreurs = []
TEXTES = {}
def _p24_tvp_fr(dp, e):   # dp : espace avant le deux-points ; e : espace dans « 30 000 $ » (chaque page garde sa typographie)
    return (f"En Colombie-Britannique, en Saskatchewan et au Manitoba, la taxe provinciale (TVP) a ses propres règles{dp}: "
            f"l'inscription se fait auprès de la province et peut être obligatoire bien avant 30{e}000{e}$, parfois dès la première "
            "vente taxable. Vérifiez auprès de votre province.")
P24_TVP_EN = ("In British Columbia, Saskatchewan and Manitoba, provincial sales tax (PST) has its own rules: you register with the "
              "province, and it may be required well before $30,000, sometimes from your first taxable sale. Check with your province.")
P24_GAB_FR = ("Sous 30 000 $ de ventes taxables sur 12 mois, vous n'avez pas à vous inscrire à la TPS/TVH (au Québec, ni à la TVQ). "
              + _p24_tvp_fr(' ', ' '))
P24_GAB_EN = ("Under $30,000 of taxable sales over 12 months, you do not have to register for GST/HST (in Québec, nor for QST). "
              + P24_TVP_EN)
P24_CLE_FR = 'la taxe provinciale (TVP) a ses propres règles'                       # repère de la phrase ajoutée
P24_CLE_EN = 'provincial sales tax (PST) has its own rules: you register with the province'
# C1 — FAQ (aide 118) : visible (apostrophes &#x27;) + JSON-LD, par _faq.
P24_118_FR_AVANT = ("Quand vos ventes taxables des 12 derniers mois approchent 30 000 $, le résumé vous avertit\u00a0: au-delà, il faut "
                    "s'inscrire aux taxes (au Québec\u00a0: Revenu Québec, pour la TPS et la TVQ\u00a0; ailleurs\u00a0: Agence du revenu "
                    "du Canada), puis entrer vos numéros dans votre profil et cocher «\u00a0Inscrit aux taxes\u00a0».")
P24_118_FR = P24_118_FR_AVANT.replace("s'inscrire aux taxes (au", "s'inscrire à la TPS/TVH (au") + ' ' + _p24_tvp_fr('\u00a0', ' ')
P24_118_EN_AVANT = ("When your taxable sales over the last 12 months get close to $30,000, the summary warns you: above that, you must "
                    "register for sales taxes (in Québec: Revenu Québec, for GST and QST; elsewhere: Canada Revenue Agency), then enter "
                    "your numbers in your profile and check “Registered for taxes”.")
P24_118_EN = P24_118_EN_AVANT.replace('register for sales taxes (in', 'register for GST/HST (in') + ' ' + P24_TVP_EN
# C2 à C5 : (page, avant, après, nombre attendu) ; chaque phrase est la même dans la FAQ visible et dans le JSON-LD (2), ou
# seulement dans le corps de la page (1).
P24_REMPL = (
    ('recu-assurance-facture-travailleur-autonome-sante.html',
     "Sous 30 000 $ de ventes taxables par année, elle n'a pas à s'inscrire.",
     "Sous 30 000 $ de ventes taxables sur 12 mois, elle n'a pas à s'inscrire à la TPS/TVH (au Québec, ni à la TVQ). "
     + _p24_tvp_fr(' ', ' '), 2),
    ('recu-assurance-facture-travailleur-autonome-sante.html',
     "Vous n'avez pas à vous inscrire, et votre facture n'indique aucune taxe ni numéro de taxes.</p>",
     "Vous n'avez pas à vous inscrire à la TPS/TVH (au Québec, ni à la TVQ), et votre facture n'indique ni ces taxes ni leurs "
     "numéros. " + _p24_tvp_fr('&nbsp;', '&nbsp;') + "</p>", 1),
    ('recu-assurance-facture-travailleur-autonome-sante.html',  # 25/12 : même formule partout (intermédiaire)
     "de ventes taxables par année</strong>", "de ventes taxables sur 12 mois</strong>", 1),
    ('en/insurance-receipt-self-employed-health.html',
     "Under $30,000 in taxable sales a year, they don't have to register.",
     "Under $30,000 of taxable sales over 12 months, they do not have to register for GST/HST (in Québec, nor for QST). "
     + P24_TVP_EN, 2),
    ('en/insurance-receipt-self-employed-health.html',
     "You do not have to register, and your invoice shows no tax and no tax number.</p>",
     "You do not have to register for GST/HST (in Québec, nor for QST), and your invoice shows neither these taxes nor their "
     "numbers. " + P24_TVP_EN + "</p>", 1),
    ('en/insurance-receipt-self-employed-health.html',  # 25/12 : same wording everywhere
     "in taxable sales a year</strong>", "of taxable sales over 12 months</strong>", 1),
    ('tps-tvh-tvq-professionnels-sante-autonomes.html',
     "Vous devez vous inscrire aux taxes seulement si vos ventes <strong>taxables</strong>",
     "Vous devez vous inscrire à la TPS/TVH (et à la TVQ au Québec) seulement si vos ventes <strong>taxables</strong>", 1),
    ('tps-tvh-tvq-professionnels-sante-autonomes.html',
     "vous devez percevoir les taxes dès la vente qui le fait dépasser.</p>",
     "vous devez percevoir les taxes dès la vente qui le fait dépasser. " + _p24_tvp_fr('&nbsp;', '&nbsp;') + "</p>", 1),
    ('en/gst-hst-qst-self-employed-health-professionals.html',
     "You must register only if your <strong>taxable</strong> sales",
     "You must register for GST/HST (and QST in Quebec) only if your <strong>taxable</strong> sales", 1),
    ('en/gst-hst-qst-self-employed-health-professionals.html',
     "you must collect tax starting with the sale that puts you over.</p>",
     "you must collect tax starting with the sale that puts you over. " + P24_TVP_EN + "</p>", 1),
    ('logiciel-kinesiologie.html', "Sous 30 000 $ de ventes taxables par année, vous n'avez pas à percevoir les taxes.", P24_GAB_FR, 2),
    ('logiciel-osteopathie.html', "Sous 30 000 $ de ventes taxables par année, vous n'avez pas à percevoir les taxes.", P24_GAB_FR, 2),
    ('en/kinesiology.html', "Below $30,000 of taxable sales a year, you do not have to collect tax.", P24_GAB_EN, 2),
    ('en/osteopathy.html', "Below $30,000 of taxable sales a year, you do not have to collect tax.", P24_GAB_EN, 2),
)
# C9 — outil des taxes par province : la table des taux (r.p = taxe provinciale : BC, MB, SK) doit être celle qu'on a lue, sinon
# « r.p » ne voudrait plus dire ces trois provinces.
P24_T = ("var T={AB:{g:5},BC:{g:5,p:7,pf:'TVP',pe:'PST'},MB:{g:5,p:7,pf:'TVD',pe:'RST'},NB:{h:15},NL:{h:15},NS:{h:14},NT:{g:5},"
         "NU:{g:5},ON:{h:13},PE:{h:15},QC:{g:5,q:9.975},SK:{g:5,p:6,pf:'TVP',pe:'PST'},YT:{g:5}};")
P24_JS_ANCIEN = ("(L?'Si vous êtes petit fournisseur (ventes taxables de 30&nbsp;000&nbsp;$ ou moins) et que vous n\\'êtes pas inscrite "
                 "ou inscrit, vous ne facturez aucune taxe.':'If you are a small supplier (taxable sales of $30,000 or less) and are "
                 "not registered, you charge no tax.')")
P24_JS_NOUVEAU = ("(L?'Si vous êtes petit fournisseur (ventes taxables de 30&nbsp;000&nbsp;$ ou moins) et que vous n\\'êtes pas inscrite "
                  "ou inscrit à la TPS, vous ne facturez pas de TPS. Pour la taxe provinciale ('+r.pf+'), vérifiez auprès de votre "
                  "province : l\\'inscription peut être obligatoire bien avant 30&nbsp;000&nbsp;$, parfois dès la première vente "
                  "taxable.':'If you are a small supplier (taxable sales of $30,000 or less) and are not registered for GST, you do not "
                  "charge GST. For the provincial tax ('+r.pe+'), check with your province: registration may be required well before "
                  "$30,000, sometimes from your first taxable sale.')")
P24_JS_AVANT = "h+='<p>'+" + P24_JS_ANCIEN + "+'</p>'}"
P24_JS_APRES = "h+='<p>'+(r.p?" + P24_JS_NOUVEAU + ":" + P24_JS_ANCIEN + ")+'</p>'}"
P24_OUTIL = ('taxe-services-sante-par-province-outil.html', 'en/tax-on-health-services-by-province-tool.html')
P24_FR = ('faq.html', 'recu-assurance-facture-travailleur-autonome-sante.html', 'tps-tvh-tvq-professionnels-sante-autonomes.html',
          'logiciel-kinesiologie.html', 'logiciel-osteopathie.html', P24_OUTIL[0])
P24_EN = ('en/faq.html', 'en/insurance-receipt-self-employed-health.html', 'en/gst-hst-qst-self-employed-health-professionals.html',
          'en/kinesiology.html', 'en/osteopathy.html', P24_OUTIL[1])
P24_LD_CHANGE = ('faq.html', 'en/faq.html', 'recu-assurance-facture-travailleur-autonome-sante.html',
                 'en/insurance-receipt-self-employed-health.html', 'logiciel-kinesiologie.html', 'logiciel-osteopathie.html',
                 'en/kinesiology.html', 'en/osteopathy.html')       # les autres pages gardent leur JSON-LD octet pour octet
# Nombre attendu de la phrase ajoutée (repère, sans apostrophe : compté dans le visible ET le JSON-LD) par page, une fois
# la partie faite (outil : 0, il a sa propre phrase).
P24_CLES = {'faq.html': 2, 'recu-assurance-facture-travailleur-autonome-sante.html': 3,
            'tps-tvh-tvq-professionnels-sante-autonomes.html': 1, 'logiciel-kinesiologie.html': 2, 'logiciel-osteopathie.html': 2,
            'en/faq.html': 2, 'en/insurance-receipt-self-employed-health.html': 3,
            'en/gst-hst-qst-self-employed-health-professionals.html': 1, 'en/kinesiology.html': 2, 'en/osteopathy.html': 2,
            P24_OUTIL[0]: 0, P24_OUTIL[1]: 0}
P24_FAUX = ("il faut s'inscrire aux taxes (au Québec", "il faut s&#x27;inscrire aux taxes (au Québec",
            "elle n'a pas à s'inscrire. Les soins", "Vous n'avez pas à vous inscrire, et votre facture n'indique aucune taxe",
            "Vous devez vous inscrire aux taxes seulement", "vous n'avez pas à percevoir les taxes",
            "you must register for sales taxes (in Québec", "they don't have to register.",
            "You do not have to register, and your invoice shows no tax", "You must register only if",
            "you do not have to collect tax.")
P24_RESA = ('rdv/', 'reservation-en-ligne.html', 'en/online-booking.html')   # pages de réservation (partie 23) : jamais touchées
P24_AVANT = {}  # texte de chaque page lu avant (JSON-LD et contrôle « changée »)
for f in P24_FR + P24_EN:
    s = _lire(f); P24_AVANT[f] = s
    if s.count(P24_CLE_FR) + s.count(P24_CLE_EN) + s.count(P24_JS_NOUVEAU) != 0:
        erreurs.append(f'{f} : texte de la partie 24 déjà présent (partie 24 déjà faite ?)')
if not erreurs:
    _faq('faq.html', P24_118_FR_AVANT, P24_118_FR)
    _faq('en/faq.html', P24_118_EN_AVANT, P24_118_EN)
    for f, avant, apres, k in P24_REMPL:
        _r(f, avant, apres, k)
    for f in P24_OUTIL:
        if _lire(f).count(P24_T) != 1: erreurs.append(f'{f} : table des taux de l\'outil introuvable ou changée (r.p ne voudrait plus dire BC, SK, MB)')
        _r(f, P24_JS_AVANT, P24_JS_APRES, 1)
P24 = {f: TEXTES[f] for f in P24_FR + P24_EN if f in TEXTES}   # pages modifiées par la partie 24 seulement
if not erreurs:
    for f, s in P24.items():
        if s == P24_AVANT[f]: erreurs.append(f'{f} : page non modifiée par la partie 24')
        if any(f.startswith(x) or f == x for x in P24_RESA): erreurs.append(f'{f} : page de réservation touchée par la partie 24')
        if s.count(P24_CLE_FR) + s.count(P24_CLE_EN) != P24_CLES[f] or (s.count(P24_CLE_EN) if f in P24_FR else s.count(P24_CLE_FR)) != 0:
            erreurs.append(f'{f} : phrase de la partie 24 {s.count(P24_CLE_FR) + s.count(P24_CLE_EN)} fois au lieu de {P24_CLES[f]} (ou dans la mauvaise langue)')
        for x in P24_FAUX:
            if x in s: erreurs.append(f'{f} : phrase fausse restée après la partie 24 : {x}')
        b_av, b_ap = _LD.findall(P24_AVANT[f]), _LD.findall(s)
        if len(b_av) != len(b_ap): erreurs.append(f'{f} : nombre de blocs JSON-LD changé')
        if f not in P24_LD_CHANGE and b_av != b_ap: erreurs.append(f'{f} : le JSON-LD de la page a changé')
        if f in P24_LD_CHANGE and b_av == b_ap: erreurs.append(f'{f} : le JSON-LD de la page n\'a pas reçu la correction')
        for b in b_ap:
            try: json.loads(b[len('<script type="application/ld+json">'):-len('</script>')])
            except Exception as e: erreurs.append(f'{f} : JSON-LD invalide après la partie 24 ({e})')
    for f in P24_OUTIL:
        s = P24.get(f, '')
        if s.count(P24_JS_APRES) != 1 or s.count(P24_JS_AVANT) != 0 or s.count(P24_JS_ANCIEN) != 1 or s.count(P24_JS_NOUVEAU) != 1:
            erreurs.append(f'{f} : résultat de l\'outil mal placé (la phrase d\'avant doit rester une fois, pour les autres provinces)')
    if P24.get(P24_OUTIL[0], '').count(P24_JS_APRES) == 1:   # le script de l'outil reste le même en FR et en EN
        js = lambda t: t[t.find("<script>(function(){var f=document.getElementById('calc')"):]
        a, b = js(P24[P24_OUTIL[0]]), js(P24.get(P24_OUTIL[1], ''))
        if a[:a.find('</script>')] != b[:b.find('</script>')]: erreurs.append('outil : le script n\'est plus le même en FR et en EN')
if erreurs or len(P24) != 12:
    print("ARRÊT (partie 24) — rien n'a été écrit par la partie 24 ; à vérifier :"); print('\n'.join(erreurs) or f'{len(P24)} pages au lieu de 12')
    print(REMETTRE); sys.exit(1)
for f, s in P24.items():
    open(f, 'w', encoding='utf-8').write(s)
print(f'OK (partie 24) : {len(P24)} pages (seuil de 30 000 $ : TPS/TVH seulement ; en C.-B., en Saskatchewan et au Manitoba, la TVP a ses propres règles, vérifiez auprès de votre province ; outil des taxes par province : résultat juste pour ces trois provinces), FR et EN, JSON-LD compris — EN ATTENTE du Oui de Nancy')
