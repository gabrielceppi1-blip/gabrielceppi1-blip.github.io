#!/bin/bash
# escaliers.sh : the same stairs in V2.6 then in V2.5, with the player's own body; journals atelier26/log/esc26.log and atelier25/log/esc25.log
S=/tmp/claude-0/s/676820219990/scratchpad; cd $S/v26
V='escalier2.js={"mode":"solo","L":[["maison_val_13",188,19.1,8],["maison_val_18",215.2,144.6,10],["maison_val_22",169.6,44.2,7],["caserne_ind_1",-266.6,-224.7,9],["maison_san_01",-17,389,20]]}'
until [ "$(free -m | awk 'NR==2{print $7}')" -gt 5000 ]; do sleep 2; done
bash atelier26/lance.sh esc26 "$V" 'escalier2.js={"carte":"marche","L":[["maison_pet_01",-29,-9,9],["maison_pet_09",30,8,8]]}' 'escalier2.js={"mode":"survie","carte":"ligne","L":[["maison_san_01",0,94,20],["maison_fer_22",-26,-61,8]]}'
until [ "$(free -m | awk 'NR==2{print $7}')" -gt 5000 ]; do sleep 2; done
bash atelier25/lance.sh esc25 "$V"
