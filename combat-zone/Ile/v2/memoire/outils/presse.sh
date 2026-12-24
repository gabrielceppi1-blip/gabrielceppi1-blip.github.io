#!/bin/bash
# bash outils/presse.sh <folder where presse_code.js goes> : our own coders (presse.c) made into presse_code.js, with clang 18 and wasm-ld
D=$(cd "$(dirname "$0")" && pwd); clang --target=wasm32 -O3 -msimd128 -mbulk-memory -ffast-math -nostdlib -Wl,--no-entry -Wl,--strip-all -Wl,-z,stack-size=16384 -Wl,--export-memory -Wall -o /tmp/presse_$$.wasm "$D/presse.c" && python3 -I -c "
import base64,sys
open(sys.argv[2]+'/presse_code.js','w').write('// Made by outils/presse.sh from outils/presse.c (our own coders). Do not touch by hand.\nexport const CODE=\''+base64.b64encode(open(sys.argv[1],'rb').read()).decode()+'\';\n')" /tmp/presse_$$.wasm "$1"; rm -f /tmp/presse_$$.wasm
