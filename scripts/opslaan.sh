#!/usr/bin/env bash
# Opslaan vanuit een GitHub-workflow (chat C). Gebruikt door archieffotos.yml, beelden-inbox.yml en
# bronnen-ophalen.yml, zodat alle workflows op dezelfde manier committen en pushen.
#
# Gebruik:  scripts/opslaan.sh "<commitbericht>" <daarna> <pad> [<pad> ...]
#   daarna = publiceren  → pages.yml starten (site opnieuw online)
#            bouwen      → beheer-bouwen.yml starten (volledige bouw; die publiceert zelf als er iets verandert)
#            niets       → alleen opslaan
# Bij een gelijktijdige push van een andere chat of workflow probeert het tot 3 keer opnieuw (rebase).
# OPNIEUW_BOUWEN="<opdracht>" (optioneel): gegenereerde bestanden (site/*.json) na het samenvoegen opnieuw
#   bouwen. Botst alleen zo'n gegenereerd bestand, dan wordt de versie van main genomen en daarna opnieuw
#   gebouwd; botst een bronbestand, dan stopt de poging (rebase afgebroken, geen half samengevoegde staat).
set -euo pipefail
bericht="$1"; daarna="$2"; shift 2
git config user.name "${GIT_NAAM:-github-actions}"
git config user.email "github-actions[bot]@users.noreply.github.com"
git add "$@"
if git diff --cached --quiet; then echo "niets te bewaren"; exit 0; fi
git commit -q -m "$bericht"
for poging in 1 2 3; do
  if ! git pull -q --rebase origin main; then
    botst=$(git diff --name-only --diff-filter=U)
    if [ -n "${OPNIEUW_BOUWEN:-}" ] && [ -n "$botst" ] && ! echo "$botst" | grep -qv '^site/.*\.json$'; then
      echo "alleen gegenereerde bestanden botsen ($(echo $botst)): versie van main nemen en opnieuw bouwen"
      for f in $botst; do git checkout --ours -- "$f"; git add "$f"; done   # bij rebase is --ours = main
      if ! GIT_EDITOR=true git rebase --continue; then git rebase --abort || true; echo "poging $poging: rebase niet af te ronden"; sleep 10; continue; fi
    else
      echo "botsing in: $(echo $botst)"; git rebase --abort || true
      echo "push mislukt (andere wijziging tussendoor), poging $poging opnieuw"; sleep 10; continue
    fi
  fi
  if [ -n "${OPNIEUW_BOUWEN:-}" ]; then
    bash -c "$OPNIEUW_BOUWEN"
    git add "$@"
    git diff --cached --quiet || git commit -q --amend --no-edit
  fi
  if git push -q origin HEAD:main; then
    case "$daarna" in
      publiceren) gh workflow run pages.yml --ref main ;;
      bouwen)     gh workflow run beheer-bouwen.yml --ref main ;;
    esac
    exit 0
  fi
  echo "push mislukt (andere wijziging tussendoor), poging $poging opnieuw"; sleep 10
done
echo "FOUT: drie keer geen push mogelijk"; exit 1
