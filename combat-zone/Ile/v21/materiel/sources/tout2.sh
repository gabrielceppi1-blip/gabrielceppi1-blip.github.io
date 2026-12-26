#!/bin/bash
# Lays the music, the beds and the mix again on S/v21/fin2/neuf/finale2_plans.js (lengths, voices) and sons/ev2.py (moments inside the shots). About two minutes.
cd "$(dirname "$0")"; python3 -B musique2.py && python3 -B lits2.py && python3 -B melange2.py
