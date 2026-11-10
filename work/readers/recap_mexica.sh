#!/bin/sh
# Redraw the captioned Mexica masters whose drawn panel labels changed in reader round 1 (10 Nov 2026).
# Run from the repo root with a Python that has Pillow. Uses a lock dir so it never runs alongside another recap.
PY=${PY:-python3}
until mkdir work/readers/.fixcap.lock 2>/dev/null; do sleep 2; done
trap "rmdir work/readers/.fixcap.lock" EXIT
$PY work/fix_caption.py mexica ai '5=Bead workshop with palm mirrors'
$PY work/fix_caption.py mexica arch_t1 '7=1760s, canal market colonnade'
$PY work/fix_caption.py mexica atlas_above '1=Chinampas and volcanoes' '3=A causeway avenue to the centre' '4=Over a canal street' '7=A canal quay at dusk'
$PY work/fix_caption.py mexica atlas_districts '6=Laundry and play: Ecatepec'
$PY work/fix_caption.py mexica atlas_tourists '3=Lookout over the chinampa lake'
$PY work/fix_caption.py mexica atlas_transport '5=Guideway ride along a canal'
$PY work/fix_caption.py mexica atlas_defence '2=Service year: a ridge lookout'
$PY work/fix_caption.py mexica digital_1 '1=Wall panels on a canal walk'
$PY work/fix_caption.py mexica display_1 '3=Market judge and clay seal' '8=Arcade wall: a glowing panel loop'
$PY work/fix_caption.py mexica economy '2=Waiting at the tortilla stall'
$PY work/fix_caption.py mexica food '1=Lakeside market stall'
$PY work/fix_caption.py mexica atlas_leisure '3=Patolli in the open air' '6=Huehuetl drummers by the lake'
$PY work/fix_caption.py mexica religion '8=Censer procession to the precinct'
echo DONE
