#!/bin/bash
# fabriquer_apk.sh <build-tools> <android.jar> <folder of the light copy> <signing key> <out.apk>
set -e
cd "$(dirname "$0")"; W=$(mktemp -d); mkdir -p "$W/assets/jeu" "$W/classes"
cp -r "$3"/* "$W/assets/jeu/"
"$1/aapt2" compile --dir res -o "$W/res.zip"
"$1/aapt2" link -o "$W/a.apk" -I "$2" --manifest AndroidManifest.xml -A "$W/assets" "$W/res.zip"
javac -nowarn -source 8 -target 8 -classpath "$2" -d "$W/classes" $(find java -name '*.java') 2>&1 | grep -v -i "warning\|Picked up" || true
"$1/d8" --min-api 24 --lib "$2" --output "$W" $(find "$W/classes" -name '*.class')
(cd "$W" && zip -qj a.apk classes.dex)
"$1/zipalign" -f 4 "$W/a.apk" "$W/b.apk"
"$1/apksigner" sign --ks "$4" --ks-pass env:CLE --out "$5" "$W/b.apk"
rm -r "$W"
