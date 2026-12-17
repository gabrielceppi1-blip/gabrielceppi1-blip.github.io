#!/bin/bash
# Fabrique l'APK Android de Cité Lumière.
# Il faut : Node 24, Java 21, le SDK Android (ANDROID_HOME), et la clé (cle-cite-lumiere.jks + keystore.properties dans ce dossier).
set -e
cd "$(dirname "$0")"
python3 ../build.py
mkdir -p www && cp ../index.html www/index.html
[ -d node_modules ] || npm install
npx cap sync android
cd android && ./gradlew assembleRelease
echo "APK : android/app/build/outputs/apk/release/app-release.apk"
