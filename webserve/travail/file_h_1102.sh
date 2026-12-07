#!/bin/zsh
# File H (après la v22) : 2e série d'écoutes (travail/ecoutes_h_liste.txt) puis retouches des reprises cachées trouvées en écoute isolée :
# v13 « Numéro 2, l'é… » (montage 36,70-37,90) et v14 « La seule façon, » (montage 18,07-19,07) -> voix -> mots refaits -> contrôles.
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
export KIT_RUSH=webserve/rush KIT_WORK=webserve/travail KIT_VAD_DB=-24; P=work/.venv/bin/python
end=$((SECONDS+18000)); until grep -q "FILE V22 FINIE" webserve/travail/file_v22_1102.log 2>/dev/null || [ $SECONDS -gt $end ]; do sleep 15; done
A=(); while read -r a b c; do [[ -z "$a" || "$a" == \#* ]] && continue; A+=("$a" "$b" "$c"); done < webserve/travail/ecoutes_h_liste.txt
$P webserve/kit_ws/ecoute.py "${A[@]}" < /dev/null > webserve/travail/derush/ecoutes_1102h.txt 2>&1
echo "ECOUTES H FINIES" >> webserve/travail/derush/ecoutes_1102h.txt
for spec in "v13_top_0001_hommes 36.70 37.90" "v14_faire_la_tache 18.07 19.07"; do
  set -- ${=spec}; V=webserve/videos/$1
  { $P webserve/kit_ws/retoucher.py $V --retirer $2 $3 && $P kit/bake_voice.py $V && \
    KIT_WHISPER=mlx-community/whisper-large-v3-mlx $P kit/make_words.py $V 2>&1 | grep -v -e Fetching -e it/s | tail -3 && \
    zsh webserve/kit_ws/controles_voix.sh $1; } < /dev/null > $V/build/retouche_h.log 2>&1
  echo "$1 : $(tail -1 $V/build/retouche_h.log)"
done
echo "H FINI"
