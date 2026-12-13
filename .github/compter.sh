#!/bin/bash
# Comptages de la repetition : nombre de fichiers contenant chaque formule,
# en excluant outils/ et .github/ (le script et le flux CONTIENNENT ces phrases,
# puisque ce sont leurs motifs de recherche : les compter serait se tromper
# soi-meme, et c est l erreur qu on a faite a la premiere repetition).
compte() {
  grep -rlF -- "$1" --include='*.html' --include='*.txt' --include='*.json' --include='*.xml' --include='*.js' . 2>/dev/null \
    | grep -vE '^\./(outils|\.github)/' | wc -l
}
for t in "Réservez votre place" "Reserve your spot" \
         "Installer l'application" "Install the app" \
         "avant le 1er janvier" "before January 1" \
         "Lancement le 1er janvier" "Launching January 1" \
         "de rabais en vous inscrivant" "off when you sign up" \
         "seront publiées" "will be published" \
         "n'apparaît pas encore dans la recherche" "does not appear in store search yet"; do
  printf '%-46s %s\n' "$t" "$(compte "$t")"
done
printf '%-46s %s\n' "sitemap : pages de telechargement" "$(grep -c 'telecharger.html\|en/download.html' sitemap.xml)"
printf '%-46s %s\n' "inscription.html : og:title present" "$(grep -c 'og:title' inscription.html)"
printf '%-46s %s\n' "en/sign-up.html : og:title present" "$(grep -c 'og:title' en/sign-up.html)"
printf '%-46s %s\n' "inscription.html : cible" "$(grep -o 'url=[^\"]*' inscription.html | head -1)"
printf '%-46s %s\n' "en/sign-up.html : cible" "$(grep -o 'url=[^\"]*' en/sign-up.html | head -1)"
