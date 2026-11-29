#!/usr/bin/env bash
# Builds the app's web preview twice:
#   app/       base /app                          → Vercel (burmese-calendar.vercel.app/app/)
#   docs/app/  base /Burmese-Family-Calendar-/app → GitHub Pages
# Expo puts some assets under assets/node_modules/, which git and Vercel skip,
# so that folder is renamed to assets/nm/ and the bundles are updated to match.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT/mobile"

build() { # $1 baseUrl, $2 output dir
  node -e '
    const fs=require("fs"),p="app.json",a=JSON.parse(fs.readFileSync(p));
    a.expo.experiments.baseUrl=process.argv[1];
    fs.writeFileSync(p, JSON.stringify(a,null,2)+"\n");' "$1"
  rm -rf "$2"
  EXPO_OFFLINE=1 CI=1 npx expo export --platform web --output-dir "$2"
  if [ -d "$2/assets/node_modules" ]; then
    mv "$2/assets/node_modules" "$2/assets/nm"
    grep -rl 'assets/node_modules/' "$2" --include='*.js' --include='*.html' | while read -r f; do
      sed -i 's#assets/node_modules/#assets/nm/#g' "$f"
    done
  fi
}

build /app "$ROOT/app"
build /Burmese-Family-Calendar-/app "$ROOT/docs/app"
# leave app.json on the GitHub Pages base it is committed with
echo "web previews written to app/ and docs/app/"
