#!/bin/bash
cd $(dirname $0);for s in ${SC:-aq ob ci};do RP=$s bash py.sh bat_rp.py $*;done
