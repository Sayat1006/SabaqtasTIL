#!/bin/bash
# art3d.sh <python> <шығыс қалта> <ені> <spp> <жұмысшы саны> [сахналар]
PY=$1; O=$2; W=$3; N=$4; J=$5; shift 5; mkdir -p $O
L=${@:-ad_cover ad_ask ad_sonsL ad_sonsR ad_khan ad_giant ad_free ad_flower tl_cover tl_noword tl_f1 tl_f2 tl_f3 tl_vowels tl_two tl_chat bz_new bz_listen}
echo $L | tr ' ' '\n' | xargs -P $J -I{} sh -c "$PY art3d.py {} $O/{}.png $W $N > $O/{}.log 2>&1 && echo ok {} || { echo FAIL {}; tail -4 $O/{}.log; }"
