"""tout.py : le kit puis tous les batiments, en un seul calcul"""
import sys,runpy
A=sys.argv[1:];K='kit' in A;A=[a for a in A if a!='kit']
if K: sys.argv=['kit_ml.py']+[a for a in A if a=='vite'];runpy.run_path('kit_ml.py',run_name='__main__')
sys.argv=['bat_ml.py']+A;runpy.run_path('bat_ml.py',run_name='__main__')
