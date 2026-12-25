#!/usr/bin/env python3
# Partie 26 (24/12/2026) : le modèle de note est retiré de l'app (iPhone : fait ; Android : 1er janvier ; aide 246).
# Le site le promettait encore. Textes alignés sur l'aide 122 et 246. FR et EN.
# À lancer APRÈS lancement_1er_janvier.py. Tout ou rien : un seul écart = rien n'est écrit.
import os, sys
os.chdir(os.path.dirname(os.path.abspath(__file__)) + '/..')
F = "l'assistant la met en forme dans le style que vous avez choisi : narrative, SOAP, SOAPIE, DAR ou hybride."
G = 'the assistant puts it in the style you chose: narrative, SOAP, SOAPIE, DAR or hybrid.'
R = []
def r(f, avant, apres, n=1):
    if not f.startswith('en/'): apres = apres.replace(' :', '\xa0:').replace(' ?', '\xa0?')  # pas de « : » seul en début de ligne
    R.append((f, avant, apres, n))
def fr(f, avant, quand, suite=''): r(f, avant, f"{quand}, vous écrivez votre note ou vous la dictez, et {F}{suite}")
def en(f, avant, quand, suite=''): r('en/' + f, avant, f"{quand}, you type your note or dictate it, and {G}{suite}")
# Pages des métiers
fr('logiciel-dietetiste-nutritionniste.html', 'Vous créez votre modèle de note une fois, puis vous le complétez à chaque rencontre.', 'À chaque rencontre')
fr('logiciel-psychoeducation-education-specialisee.html', 'Vous créez votre modèle de note une fois, puis vous le complétez à chaque rencontre.', 'À chaque rencontre')
fr('logiciel-travail-social.html', 'Vous créez votre modèle de note une fois, puis vous le complétez à chaque rencontre.', 'À chaque rencontre')
fr('logiciel-kinesiologie.html', 'Vous créez votre modèle de note une fois, puis vous le complétez à chaque séance, avec photos au besoin.', 'À chaque séance', ' Ajoutez des photos au besoin.')
fr('logiciel-osteopathie.html', 'Vous créez votre modèle de note une fois, puis vous le complétez à chaque traitement, avec photos au besoin.', 'À chaque traitement', ' Ajoutez des photos au besoin.')
fr('logiciel-orthophonie-a-domicile.html', "Vous créez une fois votre modèle de note, puis vous l'insérez à chaque séance et vous complétez.", 'À chaque séance')
r('logiciel-prelevements-a-domicile.html', 'Vous complétez votre note sur place, avec votre modèle.', "Vous écrivez ou dictez votre note sur place, et l'assistant la met en forme.")
en('dietitian-software.html', 'You create your note template once, then complete it at each appointment.', 'At each appointment')
en('psychoeducation-special-education.html', 'You create your note template once, then complete it at each meeting.', 'At each meeting')
en('social-work.html', 'You create your note template once, then complete it at each meeting.', 'At each meeting')
en('kinesiology.html', 'You create your note template once, then complete it at each session, with photos if needed.', 'At each session', ' Add photos if needed.')
en('osteopathy.html', 'You create your note template once, then complete it at each treatment, with photos if needed.', 'At each treatment', ' Add photos if needed.')
en('speech-therapy.html', 'You create your note template once, then insert it at each session and fill it in.', 'At each session')
r('en/mobile-blood-draw.html', 'You complete your note on the spot, with your template.', 'You type or dictate your note on the spot, and the assistant puts it in shape.')
r('en/home-care-nursing.html', 'CliniQ Pro lets you create your note template once and complete it at each visit, with before/after photos.', 'With CliniQ Pro, you type or dictate your note at each visit, the assistant puts it in the style you chose, and you can add before/after photos.', 2)
# Massothérapie
r('logiciel-massotherapie-a-domicile.html', "Un modèle de note pensé pour la massothérapie : ce que la personne rapporte, zones travaillées, techniques utilisées, réaction pendant le soin et conseils. Vous l'adaptez à votre façon de travailler.",
  "Vous dictez ce que la personne rapporte, les zones travaillées, les techniques utilisées, la réaction pendant le soin et vos conseils. L'assistant met la note en forme, vous la relisez et vous la corrigez.")
r('en/massage-therapy.html', 'A note template built for massage therapy: what the client reports, areas treated, techniques used, reaction during treatment and advice. You adapt it to the way you work.',
  'You dictate what the client reports, the areas treated, the techniques used, the reaction during treatment and your advice. The assistant puts the note in shape, and you read it over and correct it.')
# Denturologie
r('logiciel-denturologie.html', 'notes signées et verrouillées avec un modèle de note fait pour la denturologie, photos', 'notes signées et verrouillées, photos')
r('logiciel-denturologie.html', 'Votre modèle de note est prêt dès le départ&nbsp;: ce que la personne rapporte, observations de la prothèse et de la bouche, soins faits (ajustement, rebasage, réparation), conseils et prochaine visite.',
  "Vous dictez ce que la personne rapporte, vos observations de la prothèse et de la bouche, les soins faits (ajustement, rebasage, réparation), vos conseils et la prochaine visite. L'assistant met la note en forme.")
r('logiciel-denturologie.html', 'Ma note de denturologie est-elle déjà prête ?', 'Faut-il préparer un modèle de note de denturologie ?', 2)
r('logiciel-denturologie.html', "Oui. En choisissant Denturologie dans votre profil, vous partez d'un modèle fait pour vous : ce que la personne rapporte, observations de la prothèse et de la bouche, soins faits (ajustement, rebasage, réparation), conseils et prochaine visite. Vous pouvez le modifier à votre goût.",
  "Non. Vous dictez ou écrivez ce que vous avez observé et fait, et l'assistant propose une note dans le style que vous avez choisi. Vous la relisez et la corrigez avant de signer.", 2)
r('en/denturism.html', 'signed and locked notes with a note template made for denturism, photos', 'signed and locked notes, photos')
r('en/denturism.html', 'Your note template is ready from the start: what the person reports, observations of the denture and mouth, care provided (adjustment, reline, repair), advice and next visit.',
  'You dictate what the person reports, your observations of the denture and mouth, the care provided (adjustment, reline, repair), your advice and the next visit. The assistant puts the note in shape.')
r('en/denturism.html', 'Is my denturism note template ready?', 'Do I need to prepare a denturism note template?', 2)
r('en/denturism.html', 'Yes. When you choose Denturism in your profile, you start from a template made for you: what the person reports, observations of the denture and mouth, care provided (adjustment, reline, repair), advice and next visit. You can change it as you like.',
  'No. You dictate or type what you observed and did, and the assistant suggests a note in the style you chose. You read it over and correct it before you sign.', 2)
# Pages générales
r('logiciel-documentation-clinique.html', 'Modèles de notes, assistant de rédaction', 'Notes narratives, SOAP, SOAPIE, DAR ou hybrides, assistant de rédaction')
r('logiciel-documentation-clinique.html', '<h2>Des modèles à votre image</h2><p>Vous créez vos modèles de notes une fois, selon vos soins, puis vous les complétez à chaque visite. Un assistant peut vous aider à rédiger à partir de ce que vous dictez.',
  '<h2>Des notes dans votre style</h2><p>Vous choisissez votre style dans votre profil : narrative, SOAP, SOAPIE, DAR ou hybride. Vous écrivez la note vous-même, ou un assistant vous aide à la rédiger à partir de ce que vous dictez.')
r('en/clinical-documentation-software.html', 'Note templates, a writing assistant', 'Narrative, SOAP, SOAPIE, DAR or hybrid notes, a writing assistant')
r('en/clinical-documentation-software.html', '<h2>Templates that fit your practice</h2><p>You create your note templates once, based on your care, then complete them at each visit. An assistant can help you write from what you dictate.',
  '<h2>Notes in your style</h2><p>You choose your style in your profile: narrative, SOAP, SOAPIE, DAR or hybrid. You write the note yourself, or an assistant helps you write it from what you dictate.')
r('logiciel-gestion-clinique-canada.html', 'Des modèles de notes à votre image, un assistant', 'Des notes dans le style de votre choix (narrative, SOAP, SOAPIE, DAR ou hybride), un assistant')
r('en/clinic-management-software-canada.html', 'Note templates that fit your practice, an assistant', 'Notes in the style you choose (narrative, SOAP, SOAPIE, DAR or hybrid), an assistant')
r('meilleurs-logiciels-sante-a-son-compte-canada.html', 'notes signées et verrouillées, avec modèles et assistant de rédaction', 'notes signées et verrouillées, en 5 styles, avec assistant de rédaction')
r('meilleurs-logiciels-sante-a-son-compte-canada.html', '<strong>Notes :</strong> modèles à votre image, assistant', '<strong>Notes :</strong> 5 styles au choix (narrative, SOAP, SOAPIE, DAR, hybride), assistant')
for f in ('en/best-clinic-software-canada.html', 'en/best-software-self-employed-health-professionals-canada.html'):
    r(f, 'signed and locked notes, with templates and a writing assistant', 'signed and locked notes, in 5 styles, with a writing assistant')
    r(f, '<strong>Notes:</strong> templates that fit your practice, a writing assistant', '<strong>Notes:</strong> 5 styles to choose from (narrative, SOAP, SOAPIE, DAR, hybrid), a writing assistant')
r('index.html', 'narratives, SOAP, SOAPIE, DAR ou hybrides, avec un modèle selon la profession', 'narratives, SOAP, SOAPIE, DAR ou hybrides')
r('en/index.html', 'narrative, SOAP, SOAPIE, DAR or hybrid, with a template for your profession', 'narrative, SOAP, SOAPIE, DAR or hybrid')
# FAQ : texte de l'aide 122
r('faq.html', 'Reçoit ce que vous avez écrit, votre modèle de note et les photos de la visite que vous avez choisies (jamais si le patient a refusé ou retiré son accord aux photos).',
  "Reçoit ce que vous avez dicté ou écrit, les photos de la visite que vous avez choisies (jamais si le patient a refusé ou retiré son accord aux photos), les instruments des sachets que vous avez cochés, et votre dernière note de visite signée pour ce même patient, seulement pour retrouver votre façon de commencer et de finir. Jamais la note d'un autre patient.", 2)
r('en/faq.html', 'It receives what you wrote, your note template and the visit photos you chose (never if the patient refused or withdrew consent to photos).',
  "It receives what you dictated or wrote, the visit photos you chose (never if the patient refused or withdrew consent to photos), the instruments from the pouches you checked, and your last signed visit note for that same patient, only so it can follow the way you usually begin and end. Never another patient's note.", 2)
# Visite écran par écran
r('visite-application.html', 'La note de la visite, écrite à partir de votre modèle, puis finalisée et signée.', "La note de la visite, écrite par vous ou avec l'aide de l'assistant, puis finalisée et signée.")
r('visite-application.html', "Partir de votre modèle de note, ou écrire avec l'assistant de note\xa0: vous dictez ou écrivez ce qui sort de l'ordinaire, il propose la note selon votre modèle, et vous l'adoptez ou la corrigez.",
  "Écrire la note vous-même, ou avec l'assistant de note : vous dictez ou écrivez ce que vous avez observé et fait, il propose la note, et vous l'adoptez ou la corrigez.")
r('visite-application.html', "Le nom et les coordonnées du patient sont retirés avant tout envoi à l'assistant.", "N'écrivez aucun nom à l'assistant : par précaution, l'app retire aussi le nom et les coordonnées inscrits au dossier.")
r('en/app-tour.html', 'The visit note, written from your template, then finalized and signed.', 'The visit note, written by you or with help from the assistant, then finalized and signed.')
r('en/app-tour.html', "Start from your note template, or write with the note assistant: you dictate or type what's out of the ordinary, it suggests the note following your template, and you use it or correct it.",
  'Write the note yourself, or with the note assistant: you dictate or type what you observed and did, it suggests the note, and you use it or correct it.')
r('en/app-tour.html', "The patient's name and contact details are removed before anything is sent to the assistant.", 'Do not write any name to the assistant: as a precaution, the app also removes the name and contact details on file.')
T, err = {}, []
for f, a, b, n in R:
    if f not in T: T[f] = open(f, encoding='utf-8', newline='').read()
    k = T[f].count(a)
    if k != n: err.append(f'{f} : {k} au lieu de {n} : {a[:80]}'); continue
    T[f] = T[f].replace(a, b)
if err:
    print('ARRÊT, rien écrit :\n' + '\n'.join(err)); sys.exit(1)
for f, s in T.items(): open(f, 'w', encoding='utf-8', newline='').write(s)
print(f'OK : {len(R)} passages, {len(T)} pages.')
