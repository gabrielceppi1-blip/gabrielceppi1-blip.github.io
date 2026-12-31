#!/bin/bash
# refait.sh : copie neuve de avant/pret dans essai/ puis pose
cd $(dirname $(realpath $0)); mkdir -p essai/pret essai/data; cp avant/pret/* essai/pret/; ./pose_flou7.sh essai/pret essai/data
