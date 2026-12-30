"""lots.py : les ensembles de l'equipe batiments, plus ceux de vie4 (petites pieces d'abord)."""
import os
exec(open(os.path.dirname(os.path.abspath(__file__))+'/../batiments/lots.py',encoding='utf8').read())
LOTS.update({ # vie4 : petits ensembles, pour les petites pieces et les couloirs
 'etag1':[o(NU+'etag_fer')],'cadre1':[o(NU+'cadre_d',0,0,0,1.35)],'cadres':[o(NU+'cadre_a',-.6,0,0,1.35),o(NU+'cadre_d',.6,0,0,1.4)],'horloge1':[o(NU+'horloge',0,0,0,1.85)],
 'pile':[o(NU+'caisse_mil'),o(NU+'caisse_mil',.03,.02,4,NU+'caisse_mil')],'pile_b':[o('tf_caisse_p'),o(NU+'coffre_out',.02,.08,-6,'tf_caisse_p')],'sac_s':[o('dt_sac_a',-.2,.03),o('dt_sac_b',.18,.04,12)],'seau1':[o('dt_seau',0,.04)],
 'perf':[o('sf_m_moniteur',0,.06)],'console':[o(NU+'console'),o(NU+'pilea',.4,.03,0,NU+'console')],'coffre_g':[o('gu_caisse_m'),o('gu_caisse_f',0,.02,0,'gu_caisse_m')],'bac_v':[o('rp_bac_vert')],'fut1':[o('dt_fut_b',0,.03)],
 'paire':[o(CH,-.3,.04,8),o(CH,.32,.04,-6)],'tonneau':[o('ca_tonneau')],
})
T4={ # type de piece -> ensembles, dans l'ordre ; '|' : essayes dans l'ordre, les moins vus du batiment d'abord
 'infirmerie':P('lit_h|brancard|lit_fer','roulant|med','sdb_c|lavabo','perf|chaise','lit_h|brancard','vest_s|etagere','horloge1','plante2|plante'),
 'attente':P('attente_n|sieges|banc_g|banc|paire','distribs|fontaine','plante2|plante','table_c|coin','horloge1','sieges|paire'),
 'reserve':P('etag|etag1|etagere','stock|caisses|caisse|pile','etag1|etagere','palette|cagettes|pile_b','escabeau|diable','caisse|pile','seau|seau1','sac'),
 'vestiaire':P('vest|vest_s|casier','banc|paire','patere','vest_s|casier','lavabo','sac_s','horloge1'),
 'bureau':P('poste_pc|bur_pc|poste_n|poste','archives|livres_2|lecture_b|etag1','plante2|plante','patere','fontaine','horloge1','coin|chaise'),
 'dortoir':P('dort_b|camp2|camp_v|camp|lit_fer','vest_s|malle|pile','camp_v|camp|dort_b','coffre_g|armes','radio|carte','sac_s'),
 'cuisine':P('cui_a|cui_b|cui_c|cui_f','cui_t|table_c|table','etagere|cui_f','laitiers|cagettes','horloge1','plante|plante2','bac_v'),
 'buanderie':P('linge_m|laveuse','etagere|etag1','lavabo','seau|seau1','laveuse','patere','sac'),
 'technique':P('armoires|gene|etag1','futs|fut1','coffre_o|pile_b','escabeau|diable','seau|seau1','horloge1'),
 'archives':P('archives|livres_2|etag1|lecture_b','bur_pc|table_c|coin','livres_2|lecture_b|etag1','pile_b|malle','horloge1','plante|plante2'),
 'sanitaires':P('sdb_c|sdb_b|wc|lavabo','wc|lavabo','patere','seau1','bac_v'),
 'chambre':P('ch_c|ch_a|ch_b|lit_fer','armoire2|armoire','bur_pc|lecture_b|livres_2','malle|console','cadres|cadre1','plante2|plante','voltaire|fauteuil'),
 'salon':P('salon_a|salon_b|sofa_s|canape','salon_tv|lecture|livres_2','lecture_b|console','plante2|plante','cadres|cadre1','horl','table_c|coin'),
 'atelier':P('atelier_n|atelier_c|etabli2|etabli','etag|etag1|tour','futs|futs3|fut1','stock|caisses|caisse','diable|escabeau','coffre_o','seau|seau1','horloge1'),
 'poste_radio':P('qg|bur_pc|poste_pc','carte|radio','radio|pile','coffre_g|armes|med','chaise|paire','horloge1','etag1'),
 'cantine':P('cui_t|table_c|coin','cui_t|table|table_c','distribs|boissons','table_c|coin','horloge1','plante2|plante','bac_v'),
 'couloir':P('horloge1|cadre1|cadres','patere|plante|seau1','cadres|cadre1','console|paire'),
}
F4={'hopital':'infirmerie attente reserve infirmerie vestiaire bureau buanderie','logement':'chambre cuisine salon bureau reserve buanderie','hotel':'chambre salon chambre buanderie','bureau':'bureau archives cantine bureau technique poste_radio',
 'atelier':'atelier reserve vestiaire bureau technique cantine','ecole':'archives cantine vestiaire infirmerie bureau','magasin':'reserve bureau cantine archives','cafe':'cantine cuisine reserve bureau','gare':'attente bureau vestiaire cantine','ferme':'atelier reserve dortoir technique',
 'garage':'atelier reserve vestiaire bureau','theatre':'vestiaire salon reserve archives','cirque':'reserve vestiaire cantine','chapelle':'attente archives reserve','caserne':'dortoir poste_radio vestiaire infirmerie cantine reserve','bains':'vestiaire attente buanderie','moulin':'reserve atelier dortoir','observatoire':'bureau archives poste_radio','cabane':'dortoir cuisine reserve'}
MINI=P('sanitaires','reserve','buanderie','technique','vestiaire')      # moins de 6 m2
SERIE={'etag1','vest_s','lit_h','camp_v','dort_b','sieges','stock','cui_t','table_c','cadres'}      # ce qui se repete normalement dans une grande piece
FAM.insert(0,(r'entrepot_cl_','logement'))      # cl_brique1 et 2 sont des maisons, pas des ateliers (pieces5)
