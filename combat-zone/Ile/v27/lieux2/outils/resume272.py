"""python resume272.py <group> : what the controls say, in short."""
import sys, re, os
E = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + "/essai/"
for g in sys.argv[1:]:
    b = open(f"{E}{g}.bat").read(); [print("  !", l[:300]) for l in b.split("\n") if "RATE" in l or "Error" in l or ("NOT PLACED" in l and "NOT PLACED []" not in l)]
    for bl in re.split(r"\nTOTAL ", "\n" + open(f"{E}{g}.ctl").read())[1:]:
        n = bl.split()[0]; f = lambda p, d="?": (re.search(p, bl) or [0, d])[1]; print(n, "tri", f(r"near\+meuble\+garni (\d+)"), "(shell", f(r"'near\+meuble': (\d+)") + ")", "moyen", f(r"'moyen': (\d+)"), "far", f(r"'far': (\d+)"), "col", f(r"'col': (\d+)"), "Mo", f(r"'Mo': ([\d.]+)"), "| loot", f(r"loot (\d+/\d+)"), "doors", f(r"PASSAGES \S+: (\d+/\d+)"), "min", f(r"narrowest ([\d.]+)"), "|", "TRAP" + f(r"TRAP (.{0,90})") if "TRAP" in bl else "free", "| backs", f(r"behind ([\d.]+)"), "ghost", f(r"stop ([\d.]+)"), "nostop", f(r"without stop ([\d.]+)"), "feet", f(r"drawn ([\d.]+) %"), "| furn", f(r"FURNITURE \S+: (\d+/\d+)"), f(r"another piece (\[.{3,200})", "")[:200].replace("np.float64", ""), "NOTREACHED" + f(r"NOT REACHED (.{0,160})") if "NOT REACHED" in bl else "", "NOTWALKED" + f(r"NOT WALKED (.{0,200})").replace("np.float64", "") if "NOT WALKED" in bl else "")
        if "Traceback" in bl: print("   TRACEBACK in controls")
    if os.path.exists(f"{E}{g}.coul"): L = [l for l in open(f"{E}{g}.coul") if l.startswith("COLOUR")]; print("colours: worst gap", max([0] + [float(v) for l in L for v in re.findall(r"[\d.]+", l.split("gap")[1])]), "of", len(L), [l.split()[1] for l in L if "CHANGES" in l])
