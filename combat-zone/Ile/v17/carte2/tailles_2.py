"""Ground taken by each building of the second map: those of the island, and the new ones."""
import os, sys
for p in (os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "Plan"), "/home/user/gabrielceppi1-blip.github.io/combat-zone/Plan"): sys.path.append(p)
from tailles import SIZE, PRETES
SIZE.update(hall_acier=(40, 24), poste_radar=(13, 13), citerne=(13, 13), gare_haute=(12, 9), gare_basse=(12, 9), digue=(92, 16), viaduc=(130, 7), grue_quai=(14, 14), maison_sana=(39, 17.5), maison_motel=(33.5, 10), halle_scierie=(27.5, 13.5), halle_peage=(13.5, 22), maison_basse=(13.8, 9), commerce_cafe=(11.6, 10.8), mairie_ecole=(22.6, 12.2), eglise_creuse=(15, 32), maison_eventree=(10.8, 10.6), concasseur=(16.5, 5), silo=(5.6, 5.6), cheminee=(5.4, 5.4), mirador=(5, 12))
