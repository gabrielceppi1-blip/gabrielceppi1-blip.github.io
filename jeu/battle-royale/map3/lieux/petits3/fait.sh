#!/bin/bash
# fait.sh : tous les modeles des trois lieux
cd $(dirname $0);PV=potager bash py.sh bat_pv.py kit serre cabane sol herbe;PV=pont bash py.sh bat_pv.py pont peage sol herbe;PV=tuyaux bash py.sh bat_pv.py pile baraque sol herbe
