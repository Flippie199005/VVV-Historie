#!/usr/bin/env bash
# Opslaan vanuit een GitHub-workflow (chat C). Gebruikt door archieffotos.yml, beelden-inbox.yml en
# bronnen-ophalen.yml, zodat alle workflows op dezelfde manier committen en pushen.
#
# Gebruik:  scripts/opslaan.sh "<commitbericht>" <daarna> <pad> [<pad> ...]
#   daarna = publiceren  → pages.yml starten (site opnieuw online)
#            bouwen      → beheer-bouwen.yml starten (volledige bouw; die publiceert zelf als er iets verandert)
#            niets       → alleen opslaan
# Bij een gelijktijdige push van een andere chat of workflow probeert het tot 3 keer opnieuw (rebase).
set -euo pipefail
bericht="$1"; daarna="$2"; shift 2
git config user.name "${GIT_NAAM:-github-actions}"
git config user.email "github-actions[bot]@users.noreply.github.com"
git add "$@"
if git diff --cached --quiet; then echo "niets te bewaren"; exit 0; fi
git commit -q -m "$bericht"
for poging in 1 2 3; do
  if git pull -q --rebase origin main && git push -q origin HEAD:main; then
    case "$daarna" in
      publiceren) gh workflow run pages.yml --ref main ;;
      bouwen)     gh workflow run beheer-bouwen.yml --ref main ;;
    esac
    exit 0
  fi
  echo "push mislukt (andere wijziging tussendoor), poging $poging opnieuw"; sleep 10
done
echo "FOUT: drie keer geen push mogelijk"; exit 1
