#!/usr/bin/env python3
# Partie 27 : retire des phrases fausses du site (FR et EN). À lancer APRÈS lancement_1er_janvier.py (avant ou après 25 et 26).
# Tout ou rien : chaque texte doit être trouvé le nombre de fois attendu, sinon rien n'est écrit (code 1).
import glob,json,re,sys
# (ancien, nouveau, nombre attendu). Texte simple : cherché aussi avec &nbsp; et entités (&#x27; &quot;) et dans le JSON-LD (\").
R=[
# 1. Reçu de dépense sans réseau (rien n'est gardé en mode avion)
('Sans réseau : une photo de soin ou un reçu de dépense est gardé sur le téléphone, puis envoyé au retour du signal','Sans réseau : une photo de soin est gardée sur le téléphone, puis envoyée au retour du signal',1),
('une photo de soin ou un reçu de dépense est gardé sur le téléphone puis envoyé au retour du signal','une photo de soin est gardée sur le téléphone puis envoyée au retour du signal',1),
("Sans réseau, vous n'êtes pas bloquée ni bloqué : l'application s'ouvre, les rendez-vous, notes et photos déjà consultés restent visibles, et une photo de soin ou un reçu de dépense est gardé sur le téléphone, puis part tout seul au retour du réseau.","Sans réseau, l'application s'ouvre quand même, les rendez-vous et les notes déjà consultés restent visibles, et une photo de soin est gardée sur le téléphone, puis part toute seule au retour du réseau. Pour enregistrer une note ou une dépense, il faut le réseau.",2),
("ce qui a déjà été consulté reste visible, et une photo de soin ou un reçu de dépense part tout seul au retour du réseau.","les rendez-vous et les notes déjà consultés restent visibles, et une photo de soin part toute seule au retour du réseau. Pour enregistrer une note ou une dépense, il faut le réseau.",2),
("Oui pour les photos et les reçus : sans réseau chez un patient, vos photos de soins et vos reçus de dépenses sont gardés en sécurité dans l'application, sur votre téléphone, puis envoyés tout seuls quand le réseau revient.","Oui pour les photos de soins : sans réseau chez un patient, elles sont gardées en sécurité dans l'application, sur votre téléphone, puis envoyées toutes seules quand le réseau revient. Pour enregistrer une note ou une dépense, il faut le réseau.",4),
("une photo de soin ou un reçu de dépense attend dans l'application et part tout seul au retour du réseau","une photo de soin attend dans l'application et part toute seule au retour du réseau",4),
("<strong>Sans réseau, chez la patiente ou le patient, vous n'êtes pas bloquée ni bloqué.</strong> L'application se déverrouille quand même et vos lieux restent lisibles ; et une photo de soin ou un reçu de dépense attend et part au retour du réseau.","<strong>Sans réseau, chez la patiente ou le patient,</strong> l'application se déverrouille quand même et vos lieux restent lisibles ; et une photo de soin attend et part au retour du réseau.",1),
('Une photo de soin ou un reçu de dépense : gardé sur le téléphone, puis envoyé','Une photo de soin : gardée sur le téléphone, puis envoyée',1),
('Une photo de soin ou un reçu de dépense est gardé sur le téléphone :','Une photo de soin est gardée sur le téléphone :',2),
("Gardez le reçu papier tant que sa photo n'est pas visible dans « Mes reçus de dépenses », et ne désinstallez pas l'application","Une dépense demande Internet : gardez le reçu papier et photographiez-le au retour du réseau. Ne désinstallez pas l'application",2),
('No signal: a care photo or an expense receipt is kept on the phone, then sent when the signal returns','No signal: a care photo is kept on the phone, then sent when the signal returns',1),
('a care photo or an expense receipt is kept on the phone then sent when the signal returns','a care photo is kept on the phone then sent when the signal returns',1),
("Without a signal, you're not stuck: the app opens, appointments, notes and photos you've already viewed stay visible, and a care photo or an expense receipt is kept on the phone, then sent on its own when the signal returns.","Without a signal, the app still opens, appointments and notes you've already viewed stay visible, and a care photo is kept on the phone, then sent on its own when the signal returns. To save a note or an expense, you need a connection.",2),
("what you've already viewed stays visible, and a care photo or an expense receipt is sent on its own when the signal returns.","appointments and notes you've already viewed stay visible, and a care photo is sent on its own when the signal returns. To save a note or an expense, you need a connection.",2),
("Yes for photos and receipts: with no signal at a client's home, your care photos and expense receipts are kept safely inside the app on your phone, then sent automatically when the signal comes back.","Yes for care photos: with no signal at a client's home, they are kept safely inside the app on your phone, then sent automatically when the signal comes back. To save a note or an expense, you need a connection.",4),
('a care photo or an expense receipt waits in the app and is sent automatically when the signal comes back','a care photo waits in the app and is sent automatically when the signal comes back',4),
("<strong>With no signal at your patient's home, you're not stuck.</strong> The app still unlocks and your locations stay readable; and a care photo or an expense receipt waits and goes out when the signal comes back.","<strong>With no signal at your patient's home,</strong> the app still unlocks and your locations stay readable; and a care photo waits and goes out when the signal comes back.",1),
('A care photo or an expense receipt: kept on the phone, then sent','A care photo: kept on the phone, then sent',1),
('A care photo or an expense receipt is kept on the phone:','A care photo is kept on the phone:',2),
('Keep the paper receipt until its photo shows in “My expense receipts”, and do not uninstall the app','An expense needs Internet: keep the paper receipt and take its photo when you are back online. Do not uninstall the app',2),
# 2. Note sauvegardée : seulement avec du réseau
('Oui, la note reste en brouillon','Oui, avec du réseau : la note reste en brouillon',2),
('Yes, the note stays as a draft','Yes, with a connection: the note stays as a draft',2),
# 3. Ostéopathie : on retire l'exonération
("comme la physiothérapie, l'ostéopathie ou la chiropratique",'comme la physiothérapie ou la chiropratique',None),
('like physiotherapy, osteopathy or chiropractic','like physiotherapy or chiropractic',None),
# 4. Kilométrage : aucune journée à confirmer
("Le soir, vous confirmez la journée d'un coup d'œil. Vous photographiez",'Vous photographiez',1),
('In the evening, you confirm the day at a glance. You photograph','You photograph',1),
('Dire si un trajet douteux compte pour le travail, et confirmer une journée.','Dire si un trajet douteux compte pour le travail.',1),
('Say whether a doubtful trip counts for work, and confirm a day.','Say whether a doubtful trip counts for work.',1),
# 5. Reçus de dépenses : exportés à part
("Vos reçus de dépenses suivent, avec leurs photos. Il ne reste qu'à l'envoyer à votre comptable.","Il ne reste qu'à l'envoyer à votre comptable. Vos reçus de dépenses s'exportent à part, avec leurs photos.",1),
("Your expense receipts come along, with their photos. All that's left is to send it to your accountant.","All that's left is to send it to your accountant. Your expense receipts are exported separately, with their photos.",1),
# 6. Bien démarrer : 7 étapes
('et les 4 étapes pour être prête ou prêt','et les 7 étapes pour être prête ou prêt',2),
('and the 4 steps to start working','and the 7 steps to start working',2),
# 7. Réservation en ligne
("Vous n'avez rien à confirmer. La personne voit une confirmation claire","Dans la plupart des cas, vous n'avez rien à confirmer. La personne voit une confirmation claire",2),
('You have nothing to confirm. The person sees a clear confirmation','In most cases, you have nothing to confirm. The person sees a clear confirmation',2),
('Pour annuler, la personne vous appelle.','Pour annuler, la personne utilise le lien reçu par courriel ou vous appelle.',2),
('To cancel, the person calls you.','To cancel, the person uses the link received by email or calls you.',2),
# 8. Menu en anglais : la ligne s'appelle « Care plan »
('Menu ☰ → "PTI"','Menu ☰ → "Care plan"',4),
('the "PTI" line of the menu','the "Care plan" line of the menu',2),
]
P=sorted(glob.glob('*.html'))+sorted(glob.glob('en/*.html'))
T={f:open(f,encoding='utf-8',newline='').read() for f in P};N=dict(T);tot=0;E=[]
def motif(a):
    o=''
    for c in a:
        o+={' ':r'(?:[ \u00a0\u202f]|&nbsp;)+',"'":r"(?:'|’|&\#x27;|&\#39;)",'"':r'(?:"|\\"|&quot;)','’':"(?:'|’)"}.get(c,re.escape(c))
    return re.compile(o)
def ecrire(m,b):                       # garde la forme du passage trouvé (entités, JSON)
    s=m.group(0);q='\\"' if '\\"' in s else '&quot;' if '&quot;' in s else '"'
    ap='&#x27;' if '&#x27;' in s else '&#39;' if '&#39;' in s else '’' if '’' in s and "'" not in s else "'"
    b=b.replace('"','\0').replace("'",ap).replace('\0',q)
    return b.replace(' :','&nbsp;:').replace(' ;','&nbsp;;') if '&nbsp;' in s else b
for a,b,n in R:
    r=motif(a);k=0
    for f in P:
        N[f],c=r.subn(lambda m:ecrire(m,b),N[f]);k+=c
    tot+=k
    if k==0 or (n is not None and k!=n): E.append(f'{k} au lieu de {n} : {a[:70]}')
for f in P:
    if N[f]!=T[f]:
        for j in re.findall(r'<script type="application/ld\+json">(.*?)</script>',N[f],re.S):
            try: json.loads(j)
            except Exception as x: E.append(f'JSON-LD {f} : {x}')
if E: print('ARRET, rien écrit :');print('\n'.join(E));sys.exit(1)
M=[f for f in P if N[f]!=T[f]]
for f in M: open(f,'w',encoding='utf-8',newline='').write(N[f])
print(f'OK : {tot} passages, {len(M)} pages.')
