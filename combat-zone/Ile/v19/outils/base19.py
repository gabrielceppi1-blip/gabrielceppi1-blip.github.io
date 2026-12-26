"""v19/Base = the delivered 1.8 + real names for the weapons + the places where the new weapons and the new modes plug in. python3 base19.py ; or fait(from, to) for the assembly."""
import glob, os, re, shutil
S = '/tmp/claude-0/s/676820219990/scratchpad/'
NOMS = {'CR-4': 'M4A1', 'VK-7': 'AK-47', 'SL-7': 'SCAR-L', 'AX-3': 'AUG A3', 'KP-9': 'MP5', 'UR-45': 'UMP45', 'VP-45': 'Vector', 'SG-12': 'M870', 'SA-12': 'M1014', 'MG-5': 'M249', 'P-9': 'M9', 'TK-50': 'Desert Eagle', 'RX-6': 'Magnum 357', 'BL-30': 'L96A1', 'LR-50': 'M2010', 'GT-7': 'Minigun', 'LG-6': 'MGL', 'RK-1': 'RPG'}
def fait(DE, B):
    shutil.rmtree(B, ignore_errors=True); shutil.copytree(DE, B)
    n = 0
    for f in glob.glob(B + '*.js') + [B + 'page.html']:
        t = open(f, encoding='utf8').read(); u = re.sub(r'(?<![A-Za-z0-9-])(' + '|'.join(map(re.escape, NOMS)) + r')(?![0-9A-Za-z])', lambda m: NOMS[m[1]], t)
        if u != t: open(f, 'w', encoding='utf8').write(u); n += 1
    print('noms :', n, 'fichiers')
    def ed(f, *L):
        t = open(B + f, encoding='utf8').read()
        for o, w in L:
            k = t.count(o)
            if k != 1: print('A REPRENDRE', f, k, o[:110]); continue
            t = t.replace(o, w)
        open(B + f, 'w', encoding='utf8').write(t)
    open(B + 'armes_neuves.js', 'w', encoding='utf8').write('''// The weapons of version 1.9, one list for each workshop. One entry says everything about a weapon; the rest of the game reads it from here.
// {fam, arme: line of ARMS (fusils.js), degats, texte: [kind, words], recharge: line of FICHE, main: line of MAIN (recharges.js), cartouches: lines of CART, pieces: lines of PARTS, optiques: lines of OPT (fusils.js), butin: how often on the ground, bots: how often with a bot}
import {L as A} from './neuves_a.js';
import {L as B} from './neuves_b.js';
import {L as C} from './neuves_c.js';
export const NEUVES=[...A,...B,...C];
/** The same line of every new weapon, by name. */
export const PAR=k=>Object.fromEntries(NEUVES.filter(q=>q[k]!==undefined).map(q=>[q.arme.n,q[k]]));
/** Everything of one kind they bring together. */
export const TOUT=k=>Object.assign({},...NEUVES.map(q=>q[k]??{}));
/** Their numbers in ARMS, as often as their weight says. PREMIER: how many weapons come before them. */
export const PREMIER=18,TIRAGE=(k,f)=>NEUVES.flatMap((q,i)=>!f||f(q)?Array(q[k]??1).fill(PREMIER+i):[]);
/** The families of the ARSENAL page, in order. */
export const FAMILLES=[['assaut','Fusils d’assaut'],['pm','Mitraillettes'],['pompe','Fusils à pompe'],['precision','Précision'],['lourde','Mitrailleuses'],['poing','Armes de poing']];
''')
    for k in 'abc': open(B + f'neuves_{k}.js', 'w', encoding='utf8').write('// New weapons of version 1.9, workshop ' + k.upper() + ' (see armes_neuves.js).\nexport const L=[];\n')
    ed('fusils.js', ("import {plus} from './forge.js';", "import {plus} from './forge.js';\nimport {NEUVES,TOUT} from './armes_neuves.js';"),
       ("Ne tire jamais à tes pieds.'}];\nconst LIST=ARMS;", "Ne tire jamais à tes pieds.'},...NEUVES.map(q=>q.arme)];\nconst LIST=ARMS;"),
       (" tracantes:{t:'Traçantes',", " ...TOUT('pieces'),\n tracantes:{t:'Traçantes',"),
       ("bl_lunette:{z:.0168,at:-.093,eye:.06}};", "bl_lunette:{z:.0168,at:-.093,eye:.06},...TOUT('optiques')};"),
       ("{n:'SCAR-L',m:'sl',", "{n:'SCAR-L',m:'sl',"), ("opt:'opt_point',cal:'762',size:20,wait:.108,auto:1,snd:'tir2',rate:.92,up:.0104,wob:.0048,wide:.013,zoom:27,load:2.25,mob:.56}", "opt:'opt_point',cal:'556',size:30,wait:.094,auto:1,snd:'tir2',rate:.96,up:.0074,wob:.0042,wide:.0125,zoom:27,load:2.2,mob:.58}"))
    ed('recharges.js', ("import * as T from 'three';", "import * as T from 'three';\nimport {PAR,TOUT} from './armes_neuves.js';"),
       ("pieces:[['boite',-7.8,7.2,-6.1,-.5,-10.8,-5.1]]}};", "pieces:[['boite',-7.8,7.2,-6.1,-.5,-10.8,-5.1]]},...PAR('recharge')};"),
       ("'357':[.0059,.041,.007]};", "'357':[.0059,.041,.007],...TOUT('cartouches')};"), ("'M870':[.006,.002]};", "'M870':[.006,.002],...PAR('main')};"),
       ("'SCAR-L':{bas:-.092,axe:[0,-1,-.06],fam:'k',arm:'gauche',pt:[-.030,-.005,-.165],cart:'762'", "'SCAR-L':{bas:-.092,axe:[0,-1,-.06],fam:'k',arm:'gauche',pt:[-.030,-.005,-.165],cart:'556'"))
    ed('regles.js', ("import {sacre} from './sacre.js';", "import {sacre} from './sacre.js';\nimport {PAR,TIRAGE} from './armes_neuves.js';"), ("'MGL':90,'RPG':160}", "'MGL':90,'RPG':160,...PAR('degats')}"), ("'SCAR-L':37", "'SCAR-L':29"),
       ("SNIPE=[2,2,11],", "SNIPE=[2,2,11,...TIRAGE('butin',q=>q.fam==='precision')],SOL=[0,0,0,1,1,1,3,3,4,5,6,6,7,8,9,9,10,10,12,12,13,13,14,...TIRAGE('butin',q=>q.fam!=='precision')],"), ("pick([0,0,0,1,1,1,3,3,4,5,6,6,7,8,9,9,10,10,12,12,13,13,14])", "pick(SOL)"))
    ed('modes.js', ("import {DUR} from './dur.js';", "import {DUR} from './dur.js';\nimport {TIRAGE} from './armes_neuves.js';"), ("const GUN=()=>{return pick([0,0,0,1,1,6,6,9,9,10,12,12,13,13,7,14,8,2,11,4])};", "const ARMES=[0,0,0,1,1,6,6,9,9,10,12,12,13,13,7,14,8,2,11,4,...TIRAGE('bots')],GUN=()=>pick(ARMES);"))
    t = open(B + 'menu.js', encoding='utf8').read(); i = t.index("const SORTS=[["); j = t.index('\n', i)
    t = t[:i] + "const NEES=k=>NEUVES.filter(q=>q.fam===k).map(q=>q.arme.n),ANCIENNES={assaut:['M4A1','AK-47','SCAR-L','AUG A3'],pm:['MP5','Vector','UMP45'],pompe:['M1014','M870'],precision:['L96A1','M2010'],lourde:['M249'],poing:['M9','Desert Eagle','Magnum 357']};\n/** The families of weapons, in order: [key, name, weapons]. */\nconst SORTS=FAMILLES.map(([k,t])=>[k,t,[...ANCIENNES[k],...NEES(k)]]);" + t[j:]
    t = t.replace("import {prend,propre,rangee} from './classes.js';", "import {prend,propre,rangee} from './classes.js';\nimport {NEUVES,FAMILLES,PAR} from './armes_neuves.js';").replace("sort='toutes'", "sort='assaut'").replace("&&SORTS[0][2].includes(a.n))", "&&SORTS.some(s=>s[2].includes(a.n)))")
    k = t.index("const TEXT={"); m = t.index("};\n", k); t = t[:m] + ",...PAR('texte')" + t[m:]
    open(B + 'menu.js', 'w', encoding='utf8').write(t)
    # an older save keeps its weapons, under their new names
    ed('compte.js', ("/** Anything missing in an older account is filled in, nothing is thrown away. */\nfunction whole(a){const b=blank()", "const NOMS=" + repr(NOMS).replace('": "', '":"') + ",VIEUX=new RegExp('\"('+Object.keys(NOMS).join('|')+')\"','g');\n/** The weapons had other names before version 1.9: what was earned with them stays theirs. */\nconst noms=a=>JSON.parse(JSON.stringify(a).replace(VIEUX,(m,k)=>'\"'+NOMS[k]+'\"'));\n/** Anything missing in an older account is filled in, nothing is thrown away. */\nfunction whole(a){a=noms(a);const b=blank()"))
    for f in glob.glob(B + '*.js') + [B + 'page.html']:
        t = open(f, encoding='utf8').read(); u = re.sub(r'(?<![0-9.])([vV])1\.8(?![0-9.])', r'\g<1>1.9', t).replace("+'-8'", "+'-9'")
        if u != t: open(f, 'w', encoding='utf8').write(u); print('version', os.path.basename(f), end=' ')
    print()

if __name__ == '__main__': fait(S + 'v18/Final', S + 'v19/Base/')
