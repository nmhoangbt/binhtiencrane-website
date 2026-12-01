#!/usr/bin/env bash
# Build the site and publish it to GitHub Pages (branch main of the same repo).
# usage: ./deploy.sh "commit message"
set -euo pipefail
cd "$(dirname "$0")"
MSG="${1:-Update website}"
python3 build.py
REPO_URL="$(git remote get-url origin)"
WT="$(mktemp -d)"
git clone --quiet --depth 1 --branch main "$REPO_URL" "$WT"
find "$WT" -mindepth 1 -maxdepth 1 ! -name .git -exec rm -rf {} +
cp -r dist/. "$WT"/
rm -f "$WT/.htaccess"                       # Apache only; GitHub Pages ignores it
cd "$WT"
git add -A
if git diff --cached --quiet; then echo "No changes to publish."; exit 0; fi
git commit --quiet -m "$MSG"
git push --quiet origin main
echo "Published. GitHub Pages updates in about a minute."
