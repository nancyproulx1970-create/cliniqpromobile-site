# Les quatre requêtes génériques — ce qui a été changé, et ce qui ne l'a pas été

**Branche `seo-requetes-generiques-20261213`. Rien de publié, rien de fusionné avant le 2 janvier.**
Relevé Search Console du 11/12/2026 (28 jours, 14/11 → 11/12 : 109 clics, 7 280 impressions,
position moyenne 17,5).

> **⚠ Les pages visées sont des HYPOTHÈSES.** Le relevé ne dit pas quelle page Google associe à
> chaque requête. J'ai déduit chaque page de son titre et de son H1. **À confirmer dans Search
> Console** (onglet *Pages*, filtré sur la requête) avant de tirer des conclusions sur les
> résultats.

---

## 1. `clinic management software canada` — 258 impressions, position **38,5**

**Page supposée** : `en/clinic-management-software-canada.html` (son titre porte la requête mot pour
mot).

**Ce qui lui manquait — et ce n'est pas un mot-clé** : **trois pages anglaises visent la même
intention**, toutes bien bâties :

| Page | Titre | Mots | FAQ |
|---|---|---|---|
| `clinic-management-software-canada.html` | Clinic Management Software in Canada, All-in-One | 846 | oui + balisage |
| `clinic-software.html` | Practice and Clinic Management Software in Canada | 1 046 | oui + balisage |
| `best-clinic-software-canada.html` | Best clinic software in Canada (2026) | 1 950 | oui + balisage |

Quand trois pages se ressemblent à ce point, un moteur doit choisir — et sur un domaine jeune, il
n'en classe aucune. **La correction n'est pas d'en supprimer : chacune a sa raison d'être.** C'est
de dire laquelle est la principale.

**Fait** : un paragraphe d'introduction, sur `clinic-software.html` **et** sur
`best-clinic-software-canada.html`, qui renvoie en toutes lettres à la page principale
(« Looking for clinic management software in Canada? Start with our main page… »).

---

## 2. `logiciel saisie soins mobile` — 184 impressions, position **21,7**

**C'est la meilleure occasion des quatre** : déjà au bas de la première page.

**Page supposée** : `logiciel-documentation-clinique.html` (titre : « Logiciel de documentation
clinique et saisie mobile » ; H1 : « …avec saisie des soins sur mobile »).

**Ce qui lui manquait** : les mots y étaient, mais **la scène n'y était pas**. Une personne qui
cherche « saisie soins mobile » veut savoir si elle peut écrire sa note **debout, entre deux
patients**, pas lire une liste de fonctions.

**Fait** : le H2 « Saisie des soins sur mobile » devient « **La saisie des soins sur mobile, entre
deux patients** », suivi d'un paragraphe qui le dit concrètement — **logiciel** et **application**,
**professionnelle et professionnel**, à domicile, en clinique, en CHSLD ou en résidence, **au
Canada**, sans jamais nommer de ville.

---

## 3. `clinic office software` — 53 impressions, position **30,6**

**Page supposée** : `en/clinic-software.html`.

**Ce qui lui manquait, et c'était net** : le mot **`office`** n'apparaissait **ni dans le titre, ni
dans la description, ni dans le H1** — seulement **trois fois dans le corps**. La page parlait de
« practice », la requête dit « office ».

**Fait** — les trois endroits qui comptent :

| | Avant | Après |
|---|---|---|
| Titre | Practice and Clinic Management Software in Canada \| CliniQ Pro | **Clinic Office Software in Canada, Office or Home** \| CliniQ Pro (61 car.) |
| Description | Practice and clinic management software… at home and in clinic | **Clinic office software** for self-employed health professionals across Canada, at the office, at home or both… (161 car.) |
| H1 | Practice and clinic management software for self-employed health professionals, at home and in clinic | **Clinic office software** for self-employed health professionals, at the office, at home, or both |

`og:title` a été aligné sur le nouveau titre (il portait encore l'ancien).

---

## 4. `logiciel de documentation clinique` — 95 impressions, position **51,6**

**Page supposée** : `logiciel-documentation-clinique.html` — **la même qu'à la requête 2**.

**Et c'est tout le constat** : son titre porte **la requête exacte**, et elle est quand même à 51,6.
**Il n'y a donc rien à corriger dans les mots.** La même page est à **21,7** sur la requête 2 : la
page fonctionne, c'est l'autorité du domaine qui ne suit pas encore.

**Ce qui ferait bouger cette requête-là, et qui n'est pas de la rédaction** : l'indexation (Search
Console), les liens entrants, et le temps. Ce que le site peut faire tout de suite, c'est **mieux la
relier de l'intérieur**.

**Fait** : un lien interne depuis `dossier-patient-electronique.html`, une page proche et plus
forte, vers la page des notes.

---

## Ce que je n'ai PAS touché, exprès

- **Les balisages FAQ (JSON-LD)** : ajouter une question demande de modifier **à la fois** la FAQ
  visible et son balisage. Une seule des deux, et le balisage ment. À faire ensemble, plus tard.
- **`logiciel-clinique-sante.html`** (le jumeau français de `clinic-software.html`) : son titre et
  son H1 portent déjà « **cabinet** et clinique », l'équivalent français d'`office`. **Aucune des
  quatre requêtes n'est en jeu** ici ; le changer serait du bruit.
- **Les trois pages anglaises concurrentes** : aucune suppression, aucune fusion, aucune
  redirection. Ce serait un chantier, pas une correction, et il se décide à froid.

## Les règles de Nancy, vérifiées sur les pages touchées

**Tous les professionnels de la santé à leur compte** (domicile, cabinet, clinique, ou les trois) ·
**« logiciel » ET « application »** · **féminin et masculin** · **le Canada** nommé · **aucune
ville** · **aucun rabais d'avant-lancement**.
