# Partie 24 — texte exact AVANT et APRÈS, page par page (FR et EN)

Seuil de 30 000 $ : TPS/TVH seulement ; en Colombie-Britannique, en Saskatchewan et au Manitoba, la TVP a ses propres règles (vérifiez auprès de votre province). EN ATTENTE du Oui de Nancy. Rien n'est en ligne.

Tiré des pages elles-mêmes : copie de `main` `a2f84d8` basculée par le script `d30a59c` (parties 1 à 18 et 20 à 22), comparée à la même copie basculée par le script de cette branche (même chose + partie 24). Chaque passage est cité en entier, octet pour octet, tel qu'il est dans le fichier : `&nbsp;` = espace insécable, `&#x27;` = apostrophe, une espace insécable écrite directement apparaît comme une espace. Le JSON-LD est la copie de la FAQ lue par Google ; elle dit la même chose que le texte visible.

Rien d'autre ne change dans ces 12 pages, ni ailleurs (vérifié : 12 fichiers diffèrent, pas un de plus). Aucun chiffre par province n'est écrit.

## FAQ (copie de l'aide 118)

### FR — `faq.html` (2 passages)

**1. JSON-LD (données pour les moteurs de recherche)**

AVANT :

```text
Si l'option « Inscrit aux taxes » n'est pas cochée dans votre profil, vous ne percevez ni TPS ni TVQ sur vos factures. Le résumé l'indique : « Inscription aux taxes (TPS / TVQ) : Non » et « Taxes perçues : Aucune ».\n\nLes taxes que vous payez sur vos achats ne se récupèrent pas dans ce cas : elles sont comprises dans le montant de vos dépenses, qui restent déductibles.\n\nBeaucoup de soins de santé sont exonérés de taxes, mais les produits vendus (et certains services) sont taxables. Quand vos ventes taxables des 12 derniers mois approchent 30 000 $, le résumé vous avertit : au-delà, il faut s'inscrire aux taxes (au Québec : Revenu Québec, pour la TPS et la TVQ ; ailleurs : Agence du revenu du Canada), puis entrer vos numéros dans votre profil et cocher « Inscrit aux taxes ».\n\nVotre comptable confirme votre situation.
```

APRÈS :

```text
Si l'option « Inscrit aux taxes » n'est pas cochée dans votre profil, vous ne percevez ni TPS ni TVQ sur vos factures. Le résumé l'indique : « Inscription aux taxes (TPS / TVQ) : Non » et « Taxes perçues : Aucune ».\n\nLes taxes que vous payez sur vos achats ne se récupèrent pas dans ce cas : elles sont comprises dans le montant de vos dépenses, qui restent déductibles.\n\nBeaucoup de soins de santé sont exonérés de taxes, mais les produits vendus (et certains services) sont taxables. Quand vos ventes taxables des 12 derniers mois approchent 30 000 $, le résumé vous avertit : au-delà, il faut s'inscrire à la TPS/TVH (au Québec : Revenu Québec, pour la TPS et la TVQ ; ailleurs : Agence du revenu du Canada), puis entrer vos numéros dans votre profil et cocher « Inscrit aux taxes ». En Colombie-Britannique, en Saskatchewan et au Manitoba, la taxe provinciale (TVP) a ses propres règles : l'inscription se fait auprès de la province et peut être obligatoire bien avant 30 000 $, parfois dès la première vente taxable. Vérifiez auprès de votre province.\n\nVotre comptable confirme votre situation.
```

**2. texte visible de la page**

AVANT :

```text
<p>Beaucoup de soins de santé sont exonérés de taxes, mais les produits vendus (et certains services) sont taxables. Quand vos ventes taxables des 12 derniers mois approchent 30 000 $, le résumé vous avertit : au-delà, il faut s&#x27;inscrire aux taxes (au Québec : Revenu Québec, pour la TPS et la TVQ ; ailleurs : Agence du revenu du Canada), puis entrer vos numéros dans votre profil et cocher « Inscrit aux taxes ».</p>
```

APRÈS :

```text
<p>Beaucoup de soins de santé sont exonérés de taxes, mais les produits vendus (et certains services) sont taxables. Quand vos ventes taxables des 12 derniers mois approchent 30 000 $, le résumé vous avertit : au-delà, il faut s&#x27;inscrire à la TPS/TVH (au Québec : Revenu Québec, pour la TPS et la TVQ ; ailleurs : Agence du revenu du Canada), puis entrer vos numéros dans votre profil et cocher « Inscrit aux taxes ». En Colombie-Britannique, en Saskatchewan et au Manitoba, la taxe provinciale (TVP) a ses propres règles : l&#x27;inscription se fait auprès de la province et peut être obligatoire bien avant 30 000 $, parfois dès la première vente taxable. Vérifiez auprès de votre province.</p>
```

### EN — `en/faq.html` (2 passages)

**1. JSON-LD (données pour les moteurs de recherche)**

AVANT :

```text
If the “Registered for taxes” option is not checked in your profile, you do not collect GST or QST on your invoices. The summary says so: “Sales tax registration (GST / QST): No” and “Sales taxes collected: None”.\n\nIn that case, the taxes you pay on your purchases cannot be recovered: they are included in the amount of your expenses, which remain deductible.\n\nMany health services are tax-exempt, but products sold (and some services) are taxable. When your taxable sales over the last 12 months get close to $30,000, the summary warns you: above that, you must register for sales taxes (in Québec: Revenu Québec, for GST and QST; elsewhere: Canada Revenue Agency), then enter your numbers in your profile and check “Registered for taxes”.\n\nYour accountant confirms your situation.
```

APRÈS :

```text
If the “Registered for taxes” option is not checked in your profile, you do not collect GST or QST on your invoices. The summary says so: “Sales tax registration (GST / QST): No” and “Sales taxes collected: None”.\n\nIn that case, the taxes you pay on your purchases cannot be recovered: they are included in the amount of your expenses, which remain deductible.\n\nMany health services are tax-exempt, but products sold (and some services) are taxable. When your taxable sales over the last 12 months get close to $30,000, the summary warns you: above that, you must register for GST/HST (in Québec: Revenu Québec, for GST and QST; elsewhere: Canada Revenue Agency), then enter your numbers in your profile and check “Registered for taxes”. In British Columbia, Saskatchewan and Manitoba, provincial sales tax (PST) has its own rules: you register with the province, and it may be required well before $30,000, sometimes from your first taxable sale. Check with your province.\n\nYour accountant confirms your situation.
```

**2. texte visible de la page**

AVANT :

```text
<p>Many health services are tax-exempt, but products sold (and some services) are taxable. When your taxable sales over the last 12 months get close to $30,000, the summary warns you: above that, you must register for sales taxes (in Québec: Revenu Québec, for GST and QST; elsewhere: Canada Revenue Agency), then enter your numbers in your profile and check “Registered for taxes”.</p>
```

APRÈS :

```text
<p>Many health services are tax-exempt, but products sold (and some services) are taxable. When your taxable sales over the last 12 months get close to $30,000, the summary warns you: above that, you must register for GST/HST (in Québec: Revenu Québec, for GST and QST; elsewhere: Canada Revenue Agency), then enter your numbers in your profile and check “Registered for taxes”. In British Columbia, Saskatchewan and Manitoba, provincial sales tax (PST) has its own rules: you register with the province, and it may be required well before $30,000, sometimes from your first taxable sale. Check with your province.</p>
```

## Reçu d'assurance

### FR — `recu-assurance-facture-travailleur-autonome-sante.html` (3 passages ; 25/12 : le 2e passage dit aussi « sur 12 mois » dans son titre en gras, demande de l'intermédiaire)

**1. JSON-LD (données pour les moteurs de recherche)**

AVANT :

```text
Seulement si ses services sont taxables et qu'elle est inscrite aux taxes. Sous 30 000 $ de ventes taxables par année, elle n'a pas à s'inscrire. Les soins de santé exonérés n'ont jamais de taxes.
```

APRÈS :

```text
Seulement si ses services sont taxables et qu'elle est inscrite aux taxes. Sous 30 000 $ de ventes taxables sur 12 mois, elle n'a pas à s'inscrire à la TPS/TVH (au Québec, ni à la TVQ). En Colombie-Britannique, en Saskatchewan et au Manitoba, la taxe provinciale (TVP) a ses propres règles : l'inscription se fait auprès de la province et peut être obligatoire bien avant 30 000 $, parfois dès la première vente taxable. Vérifiez auprès de votre province. Les soins de santé exonérés n'ont jamais de taxes.
```

**2. texte visible de la page**

AVANT :

```text
<p><strong>Vos services sont taxables et vous gagnez moins de 30&nbsp;000&nbsp;$ de ventes taxables par année</strong>&nbsp;: vous êtes un petit fournisseur. Vous n'avez pas à vous inscrire, et votre facture n'indique aucune taxe ni numéro de taxes.</p>
```

APRÈS :

```text
<p><strong>Vos services sont taxables et vous gagnez moins de 30&nbsp;000&nbsp;$ de ventes taxables sur 12 mois</strong>&nbsp;: vous êtes un petit fournisseur. Vous n'avez pas à vous inscrire à la TPS/TVH (au Québec, ni à la TVQ), et votre facture n'indique ni ces taxes ni leurs numéros. En Colombie-Britannique, en Saskatchewan et au Manitoba, la taxe provinciale (TVP) a ses propres règles&nbsp;: l'inscription se fait auprès de la province et peut être obligatoire bien avant 30&nbsp;000&nbsp;$, parfois dès la première vente taxable. Vérifiez auprès de votre province.</p>
```

**3. texte visible de la page**

AVANT :

```text
<p>Seulement si ses services sont taxables et qu'elle est inscrite aux taxes. Sous 30 000 $ de ventes taxables par année, elle n'a pas à s'inscrire. Les soins de santé exonérés n'ont jamais de taxes.</p>
```

APRÈS :

```text
<p>Seulement si ses services sont taxables et qu'elle est inscrite aux taxes. Sous 30 000 $ de ventes taxables sur 12 mois, elle n'a pas à s'inscrire à la TPS/TVH (au Québec, ni à la TVQ). En Colombie-Britannique, en Saskatchewan et au Manitoba, la taxe provinciale (TVP) a ses propres règles : l'inscription se fait auprès de la province et peut être obligatoire bien avant 30 000 $, parfois dès la première vente taxable. Vérifiez auprès de votre province. Les soins de santé exonérés n'ont jamais de taxes.</p>
```

### EN — `en/insurance-receipt-self-employed-health.html` (3 passages)

**1. JSON-LD (données pour les moteurs de recherche)**

AVANT :

```text
Only if their services are taxable and they are registered. Under $30,000 in taxable sales a year, they don't have to register. Exempt health care never has tax.
```

APRÈS :

```text
Only if their services are taxable and they are registered. Under $30,000 of taxable sales over 12 months, they do not have to register for GST/HST (in Québec, nor for QST). In British Columbia, Saskatchewan and Manitoba, provincial sales tax (PST) has its own rules: you register with the province, and it may be required well before $30,000, sometimes from your first taxable sale. Check with your province. Exempt health care never has tax.
```

**2. texte visible de la page**

AVANT :

```text
<p><strong>Your services are taxable and you earn under $30,000 in taxable sales a year</strong>: you are a small supplier. You do not have to register, and your invoice shows no tax and no tax number.</p>
```

APRÈS :

```text
<p><strong>Your services are taxable and you earn under $30,000 of taxable sales over 12 months</strong>: you are a small supplier. You do not have to register for GST/HST (in Québec, nor for QST), and your invoice shows neither these taxes nor their numbers. In British Columbia, Saskatchewan and Manitoba, provincial sales tax (PST) has its own rules: you register with the province, and it may be required well before $30,000, sometimes from your first taxable sale. Check with your province.</p>
```

**3. texte visible de la page**

AVANT :

```text
<p>Only if their services are taxable and they are registered. Under $30,000 in taxable sales a year, they don't have to register. Exempt health care never has tax.</p>
```

APRÈS :

```text
<p>Only if their services are taxable and they are registered. Under $30,000 of taxable sales over 12 months, they do not have to register for GST/HST (in Québec, nor for QST). In British Columbia, Saskatchewan and Manitoba, provincial sales tax (PST) has its own rules: you register with the province, and it may be required well before $30,000, sometimes from your first taxable sale. Check with your province. Exempt health care never has tax.</p>
```

## Guide TPS, TVH et TVQ

### FR — `tps-tvh-tvq-professionnels-sante-autonomes.html` (2 passages)

**1. texte visible de la page**

AVANT :

```text
<p class="intro"><strong>En bref :</strong> la plupart des soins de santé donnés par une professionnelle ou un professionnel d'une profession reconnue sont exonérés de TPS/TVH et de TVQ&nbsp;: vous ne facturez pas de taxes sur ces soins. Vous devez vous inscrire aux taxes seulement si vos ventes <strong>taxables</strong> (produits vendus, services esthétiques, etc.) dépassent 30&nbsp;000&nbsp;$.</p>
```

APRÈS :

```text
<p class="intro"><strong>En bref :</strong> la plupart des soins de santé donnés par une professionnelle ou un professionnel d'une profession reconnue sont exonérés de TPS/TVH et de TVQ&nbsp;: vous ne facturez pas de taxes sur ces soins. Vous devez vous inscrire à la TPS/TVH (et à la TVQ au Québec) seulement si vos ventes <strong>taxables</strong> (produits vendus, services esthétiques, etc.) dépassent 30&nbsp;000&nbsp;$.</p>
```

**2. texte visible de la page**

AVANT :

```text
<p>Vous êtes un «&nbsp;petit fournisseur&nbsp;» tant que vos ventes <strong>taxables</strong> ne dépassent pas 30&nbsp;000&nbsp;$ dans un trimestre ni sur les quatre derniers trimestres. Vos soins exonérés ne comptent pas dans ce total. C'est un total de ventes, pas de profit. Si vous dépassez le seuil dans un seul trimestre, vous devez percevoir les taxes dès la vente qui le fait dépasser.</p>
```

APRÈS :

```text
<p>Vous êtes un «&nbsp;petit fournisseur&nbsp;» tant que vos ventes <strong>taxables</strong> ne dépassent pas 30&nbsp;000&nbsp;$ dans un trimestre ni sur les quatre derniers trimestres. Vos soins exonérés ne comptent pas dans ce total. C'est un total de ventes, pas de profit. Si vous dépassez le seuil dans un seul trimestre, vous devez percevoir les taxes dès la vente qui le fait dépasser. En Colombie-Britannique, en Saskatchewan et au Manitoba, la taxe provinciale (TVP) a ses propres règles&nbsp;: l'inscription se fait auprès de la province et peut être obligatoire bien avant 30&nbsp;000&nbsp;$, parfois dès la première vente taxable. Vérifiez auprès de votre province.</p>
```

### EN — `en/gst-hst-qst-self-employed-health-professionals.html` (2 passages)

**1. texte visible de la page**

AVANT :

```text
<p class="intro"><strong>Short answer:</strong> most health care given by a member of a recognized profession is exempt from GST/HST (and QST in Quebec): you do not charge tax on that care. You must register only if your <strong>taxable</strong> sales (products sold, cosmetic services, etc.) exceed $30,000.</p>
```

APRÈS :

```text
<p class="intro"><strong>Short answer:</strong> most health care given by a member of a recognized profession is exempt from GST/HST (and QST in Quebec): you do not charge tax on that care. You must register for GST/HST (and QST in Quebec) only if your <strong>taxable</strong> sales (products sold, cosmetic services, etc.) exceed $30,000.</p>
```

**2. texte visible de la page**

AVANT :

```text
<p>You are a "small supplier" as long as your <strong>taxable</strong> sales do not exceed $30,000 in a single quarter or over the last four quarters. Your exempt care does not count in that total. It is a total of sales, not profit. If you go over the threshold in a single quarter, you must collect tax starting with the sale that puts you over.</p>
```

APRÈS :

```text
<p>You are a "small supplier" as long as your <strong>taxable</strong> sales do not exceed $30,000 in a single quarter or over the last four quarters. Your exempt care does not count in that total. It is a total of sales, not profit. If you go over the threshold in a single quarter, you must collect tax starting with the sale that puts you over. In British Columbia, Saskatchewan and Manitoba, provincial sales tax (PST) has its own rules: you register with the province, and it may be required well before $30,000, sometimes from your first taxable sale. Check with your province.</p>
```

## Kinésiologie

### FR — `logiciel-kinesiologie.html` (2 passages)

**1. JSON-LD (données pour les moteurs de recherche)**

AVANT :

```text
En général, oui : la kinésiologie ne figure pas dans la liste des services de santé exonérés de TPS/TVH et de TVQ. Sous 30 000 $ de ventes taxables par année, vous n'avez pas à percevoir les taxes. En cas de doute, vérifiez auprès de l'ARC ou de Revenu Québec. Voyez notre <a href='tps-tvh-tvq-professionnels-sante-autonomes.html'>guide des taxes</a>.
```

APRÈS :

```text
En général, oui : la kinésiologie ne figure pas dans la liste des services de santé exonérés de TPS/TVH et de TVQ. Sous 30 000 $ de ventes taxables sur 12 mois, vous n'avez pas à vous inscrire à la TPS/TVH (au Québec, ni à la TVQ). En Colombie-Britannique, en Saskatchewan et au Manitoba, la taxe provinciale (TVP) a ses propres règles : l'inscription se fait auprès de la province et peut être obligatoire bien avant 30 000 $, parfois dès la première vente taxable. Vérifiez auprès de votre province. En cas de doute, vérifiez auprès de l'ARC ou de Revenu Québec. Voyez notre <a href='tps-tvh-tvq-professionnels-sante-autonomes.html'>guide des taxes</a>.
```

**2. texte visible de la page**

AVANT :

```text
<p>En général, oui : la kinésiologie ne figure pas dans la liste des services de santé exonérés de TPS/TVH et de TVQ. Sous 30 000 $ de ventes taxables par année, vous n'avez pas à percevoir les taxes. En cas de doute, vérifiez auprès de l'ARC ou de Revenu Québec. Voyez notre <a href='tps-tvh-tvq-professionnels-sante-autonomes.html'>guide des taxes</a>.</p>
```

APRÈS :

```text
<p>En général, oui : la kinésiologie ne figure pas dans la liste des services de santé exonérés de TPS/TVH et de TVQ. Sous 30 000 $ de ventes taxables sur 12 mois, vous n'avez pas à vous inscrire à la TPS/TVH (au Québec, ni à la TVQ). En Colombie-Britannique, en Saskatchewan et au Manitoba, la taxe provinciale (TVP) a ses propres règles : l'inscription se fait auprès de la province et peut être obligatoire bien avant 30 000 $, parfois dès la première vente taxable. Vérifiez auprès de votre province. En cas de doute, vérifiez auprès de l'ARC ou de Revenu Québec. Voyez notre <a href='tps-tvh-tvq-professionnels-sante-autonomes.html'>guide des taxes</a>.</p>
```

### EN — `en/kinesiology.html` (2 passages)

**1. JSON-LD (données pour les moteurs de recherche)**

AVANT :

```text
Generally, yes: kinesiology is not on the list of health services exempt from GST/HST (and QST in Quebec). Below $30,000 of taxable sales a year, you do not have to collect tax. If in doubt, check with the CRA or your provincial tax authority. See our <a href='gst-hst-qst-self-employed-health-professionals.html'>tax guide</a>.
```

APRÈS :

```text
Generally, yes: kinesiology is not on the list of health services exempt from GST/HST (and QST in Quebec). Under $30,000 of taxable sales over 12 months, you do not have to register for GST/HST (in Québec, nor for QST). In British Columbia, Saskatchewan and Manitoba, provincial sales tax (PST) has its own rules: you register with the province, and it may be required well before $30,000, sometimes from your first taxable sale. Check with your province. If in doubt, check with the CRA or your provincial tax authority. See our <a href='gst-hst-qst-self-employed-health-professionals.html'>tax guide</a>.
```

**2. texte visible de la page**

AVANT :

```text
<p>Generally, yes: kinesiology is not on the list of health services exempt from GST/HST (and QST in Quebec). Below $30,000 of taxable sales a year, you do not have to collect tax. If in doubt, check with the CRA or your provincial tax authority. See our <a href='gst-hst-qst-self-employed-health-professionals.html'>tax guide</a>.</p>
```

APRÈS :

```text
<p>Generally, yes: kinesiology is not on the list of health services exempt from GST/HST (and QST in Quebec). Under $30,000 of taxable sales over 12 months, you do not have to register for GST/HST (in Québec, nor for QST). In British Columbia, Saskatchewan and Manitoba, provincial sales tax (PST) has its own rules: you register with the province, and it may be required well before $30,000, sometimes from your first taxable sale. Check with your province. If in doubt, check with the CRA or your provincial tax authority. See our <a href='gst-hst-qst-self-employed-health-professionals.html'>tax guide</a>.</p>
```

## Ostéopathie

### FR — `logiciel-osteopathie.html` (2 passages)

**1. JSON-LD (données pour les moteurs de recherche)**

AVANT :

```text
Oui, quand elle est pratiquée par une personne qui n'est pas médecin : l'ostéopathie manuelle n'est réglementée dans aucune province, et le budget fédéral de 2025 a confirmé qu'elle est taxable (TPS/TVH, et TVQ au Québec). Sous 30 000 $ de ventes taxables par année, vous n'avez pas à percevoir les taxes. Voyez notre <a href='tps-tvh-tvq-professionnels-sante-autonomes.html'>guide des taxes</a>.
```

APRÈS :

```text
Oui, quand elle est pratiquée par une personne qui n'est pas médecin : l'ostéopathie manuelle n'est réglementée dans aucune province, et le budget fédéral de 2025 a confirmé qu'elle est taxable (TPS/TVH, et TVQ au Québec). Sous 30 000 $ de ventes taxables sur 12 mois, vous n'avez pas à vous inscrire à la TPS/TVH (au Québec, ni à la TVQ). En Colombie-Britannique, en Saskatchewan et au Manitoba, la taxe provinciale (TVP) a ses propres règles : l'inscription se fait auprès de la province et peut être obligatoire bien avant 30 000 $, parfois dès la première vente taxable. Vérifiez auprès de votre province. Voyez notre <a href='tps-tvh-tvq-professionnels-sante-autonomes.html'>guide des taxes</a>.
```

**2. texte visible de la page**

AVANT :

```text
<p>Oui, quand elle est pratiquée par une personne qui n'est pas médecin : l'ostéopathie manuelle n'est réglementée dans aucune province, et le budget fédéral de 2025 a confirmé qu'elle est taxable (TPS/TVH, et TVQ au Québec). Sous 30 000 $ de ventes taxables par année, vous n'avez pas à percevoir les taxes. Voyez notre <a href='tps-tvh-tvq-professionnels-sante-autonomes.html'>guide des taxes</a>.</p>
```

APRÈS :

```text
<p>Oui, quand elle est pratiquée par une personne qui n'est pas médecin : l'ostéopathie manuelle n'est réglementée dans aucune province, et le budget fédéral de 2025 a confirmé qu'elle est taxable (TPS/TVH, et TVQ au Québec). Sous 30 000 $ de ventes taxables sur 12 mois, vous n'avez pas à vous inscrire à la TPS/TVH (au Québec, ni à la TVQ). En Colombie-Britannique, en Saskatchewan et au Manitoba, la taxe provinciale (TVP) a ses propres règles : l'inscription se fait auprès de la province et peut être obligatoire bien avant 30 000 $, parfois dès la première vente taxable. Vérifiez auprès de votre province. Voyez notre <a href='tps-tvh-tvq-professionnels-sante-autonomes.html'>guide des taxes</a>.</p>
```

### EN — `en/osteopathy.html` (2 passages)

**1. JSON-LD (données pour les moteurs de recherche)**

AVANT :

```text
Yes, when it is provided by someone who is not a physician: manual osteopathy is not regulated in any province, and the 2025 federal budget confirmed it is subject to GST/HST (and QST in Quebec). Below $30,000 of taxable sales a year, you do not have to collect tax. See our <a href='gst-hst-qst-self-employed-health-professionals.html'>tax guide</a>.
```

APRÈS :

```text
Yes, when it is provided by someone who is not a physician: manual osteopathy is not regulated in any province, and the 2025 federal budget confirmed it is subject to GST/HST (and QST in Quebec). Under $30,000 of taxable sales over 12 months, you do not have to register for GST/HST (in Québec, nor for QST). In British Columbia, Saskatchewan and Manitoba, provincial sales tax (PST) has its own rules: you register with the province, and it may be required well before $30,000, sometimes from your first taxable sale. Check with your province. See our <a href='gst-hst-qst-self-employed-health-professionals.html'>tax guide</a>.
```

**2. texte visible de la page**

AVANT :

```text
<p>Yes, when it is provided by someone who is not a physician: manual osteopathy is not regulated in any province, and the 2025 federal budget confirmed it is subject to GST/HST (and QST in Quebec). Below $30,000 of taxable sales a year, you do not have to collect tax. See our <a href='gst-hst-qst-self-employed-health-professionals.html'>tax guide</a>.</p>
```

APRÈS :

```text
<p>Yes, when it is provided by someone who is not a physician: manual osteopathy is not regulated in any province, and the 2025 federal budget confirmed it is subject to GST/HST (and QST in Quebec). Under $30,000 of taxable sales over 12 months, you do not have to register for GST/HST (in Québec, nor for QST). In British Columbia, Saskatchewan and Manitoba, provincial sales tax (PST) has its own rules: you register with the province, and it may be required well before $30,000, sometimes from your first taxable sale. Check with your province. See our <a href='gst-hst-qst-self-employed-health-professionals.html'>tax guide</a>.</p>
```

## Outil « Quelle taxe sur mes services ? » (résultat)

### FR — `taxe-services-sante-par-province-outil.html` (1 passage)

**1. script de l'outil (le même dans la page FR et la page EN)**

AVANT :

```text
h+='<p>'+(L?'Si vous êtes petit fournisseur (ventes taxables de 30&nbsp;000&nbsp;$ ou moins) et que vous n\'êtes pas inscrite ou inscrit, vous ne facturez aucune taxe.':'If you are a small supplier (taxable sales of $30,000 or less) and are not registered, you charge no tax.')+'</p>'}
```

APRÈS :

```text
h+='<p>'+(r.p?(L?'Si vous êtes petit fournisseur (ventes taxables de 30&nbsp;000&nbsp;$ ou moins) et que vous n\'êtes pas inscrite ou inscrit à la TPS, vous ne facturez pas de TPS. Pour la taxe provinciale ('+r.pf+'), vérifiez auprès de votre province : l\'inscription peut être obligatoire bien avant 30&nbsp;000&nbsp;$, parfois dès la première vente taxable.':'If you are a small supplier (taxable sales of $30,000 or less) and are not registered for GST, you do not charge GST. For the provincial tax ('+r.pe+'), check with your province: registration may be required well before $30,000, sometimes from your first taxable sale.'):(L?'Si vous êtes petit fournisseur (ventes taxables de 30&nbsp;000&nbsp;$ ou moins) et que vous n\'êtes pas inscrite ou inscrit, vous ne facturez aucune taxe.':'If you are a small supplier (taxable sales of $30,000 or less) and are not registered, you charge no tax.'))+'</p>'}
```

### EN — `en/tax-on-health-services-by-province-tool.html` (1 passage)

**1. script de l'outil (le même dans la page FR et la page EN)**

AVANT :

```text
h+='<p>'+(L?'Si vous êtes petit fournisseur (ventes taxables de 30&nbsp;000&nbsp;$ ou moins) et que vous n\'êtes pas inscrite ou inscrit, vous ne facturez aucune taxe.':'If you are a small supplier (taxable sales of $30,000 or less) and are not registered, you charge no tax.')+'</p>'}
```

APRÈS :

```text
h+='<p>'+(r.p?(L?'Si vous êtes petit fournisseur (ventes taxables de 30&nbsp;000&nbsp;$ ou moins) et que vous n\'êtes pas inscrite ou inscrit à la TPS, vous ne facturez pas de TPS. Pour la taxe provinciale ('+r.pf+'), vérifiez auprès de votre province : l\'inscription peut être obligatoire bien avant 30&nbsp;000&nbsp;$, parfois dès la première vente taxable.':'If you are a small supplier (taxable sales of $30,000 or less) and are not registered for GST, you do not charge GST. For the provincial tax ('+r.pe+'), check with your province: registration may be required well before $30,000, sometimes from your first taxable sale.'):(L?'Si vous êtes petit fournisseur (ventes taxables de 30&nbsp;000&nbsp;$ ou moins) et que vous n\'êtes pas inscrite ou inscrit, vous ne facturez aucune taxe.':'If you are a small supplier (taxable sales of $30,000 or less) and are not registered, you charge no tax.'))+'</p>'}
```

### Ce que la personne lit dans le résultat de l'outil (rendu réel, éprouvé dans Node pour les 13 provinces et territoires × 11 services, FR et EN)

Seules 9 combinaisons sur 143 changent dans chaque langue : Colombie-Britannique, Manitoba et Saskatchewan, pour les services taxables (kinésiologie, esthétique, produits). Les soins exonérés et la massothérapie n'affichaient pas cette phrase et ne changent pas. Les 10 autres provinces et territoires gardent la phrase d'avant, juste pour eux.

| Province | AVANT (FR) | APRÈS (FR) |
|---|---|---|
| C.-B., Sask. | Si vous êtes petit fournisseur (ventes taxables de 30 000 $ ou moins) et que vous n'êtes pas inscrite ou inscrit, vous ne facturez aucune taxe. | Si vous êtes petit fournisseur (ventes taxables de 30 000 $ ou moins) et que vous n'êtes pas inscrite ou inscrit à la TPS, vous ne facturez pas de TPS. Pour la taxe provinciale (TVP), vérifiez auprès de votre province : l'inscription peut être obligatoire bien avant 30 000 $, parfois dès la première vente taxable. |
| Manitoba | (même phrase) | (même phrase, avec « (TVD) », le nom que l'outil donne déjà à la taxe du Manitoba dans sa phrase voisine) |
| Autres | (même phrase) | inchangée |

| Province | AVANT (EN) | APRÈS (EN) |
|---|---|---|
| B.C., Sask. | If you are a small supplier (taxable sales of $30,000 or less) and are not registered, you charge no tax. | If you are a small supplier (taxable sales of $30,000 or less) and are not registered for GST, you do not charge GST. For the provincial tax (PST), check with your province: registration may be required well before $30,000, sometimes from your first taxable sale. |
| Manitoba | (same sentence) | (same sentence, with “(RST)”, the name the tool already uses for Manitoba's tax) |
| Others | (same sentence) | unchanged |

## Notes pour la relecture

1. **FAQ (`faq.html`, `en/faq.html`)** : c'est le texte de l'aide 118 posée (migration `20261224002200`), mot pour mot, **sans sa dernière phrase** sur le « Numéro TVP » (« La TVP ne s'ajoute à vos factures que si votre « Numéro TVP » est entré dans votre profil. ») : elle décrit l'app, pas une règle de taxe, et n'est pas une phrase fausse du site. Si Nancy veut la FAQ identique à l'aide 118, l'ajouter est une ligne de plus dans la partie 24.
2. **Gabarit** : « sur 12 mois » remplace « par année » partout où la phrase est remplacée (texte du gabarit). Kinésiologie et ostéopathie : « vous n'avez pas à percevoir les taxes » devient le gabarit entier (« vous n'avez pas à vous inscrire à la TPS/TVH (au Québec, ni à la TVQ) » + la phrase sur la TVP).
3. **Typographie** : chaque page garde la sienne (espace insécable avant le deux-points dans la FAQ française et dans le corps des pages reçu et guide ; `&nbsp;` dans « 30&nbsp;000&nbsp;$ » là où la page l'écrit ainsi).
4. **JSON-LD** : corrigé partout où la phrase y était (FAQ, reçu, kinésiologie, ostéopathie, FR et EN) et toujours valide ; inchangé, octet pour octet, dans le guide et dans l'outil (la phrase n'y est pas).
5. **Pas touché (version de janvier)** : les pages seulement incomplètes (psychoéducation, `en/massage-therapy.html`, dépenses et comptable, texte de la page de l'outil, `llms.txt`, calculateur du seuil, massothérapie 2026). Aucune page de réservation n'est touchée (partie 23 à part).
