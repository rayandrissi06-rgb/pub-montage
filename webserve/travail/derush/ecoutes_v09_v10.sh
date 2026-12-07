#!/bin/zsh
# Écoutes isolées (large-v3, « avec les répétitions ») des morceaux candidats des vidéos 09 (rush 0049) et 10 (rush 0050)
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage/webserve"
end=$((SECONDS+3600)); until grep -q "FILE 2 FINIE" travail/file_2.log 2>/dev/null || [ $SECONDS -gt $end ]; do sleep 10; done
E="../webseve valeur tablette/kit_tab/ecoute.py"; P=../work/.venv/bin/python
{
echo "######## v09 (0049)"
echo "# accroche (fin variable)"; $P "$E" 0049 22.45 25.30 27.30 29.15
echo "# accroche (début variable)"; $P "$E" 0049 -25.30 22.45 22.90 23.40
echo "# soif (fin variable)"; $P "$E" 0049 41.50 43.50 45.60 45.75 45.95 46.60
echo "# c'est tout ce qu'il me faut (début variable)"; $P "$E" 0049 -55.25 49.90 51.00 51.70
echo "# là aujourd'hui… c'est ok"; $P "$E" 0049 55.25 59.50 64.45
echo "# même ressource… boire"; $P "$E" 0049 70.45 73.60 76.20 82.00 84.70 87.60
echo "# ne plus y penser… etc."; $P "$E" 0049 96.90 99.00 102.75 107.40 111.65
echo "# mêmes choses… libéré"; $P "$E" 0049 116.50 119.30 122.95
echo "# pensées… veux dire"; $P "$E" 0049 126.85 130.72 131.70
echo "######## v10 (0050)"
echo "# accroche"; $P "$E" 0050 82.00 88.45 92.60 94.85
echo "# parfois même pas tant que ça"; $P "$E" 0050 107.55 109.30
echo "# liberté"; $P "$E" 0050 125.32 129.10 132.10
echo "# illusion (dernière prise / prise de 163 s)"; $P "$E" 0050 183.80 187.85; $P "$E" 0050 163.60 171.30
echo "# 13 heures"; $P "$E" 0050 274.25 276.40 282.00
echo "# version de toi"; $P "$E" 0050 292.40 295.40 300.10
echo "# c'est normal (fin variable)"; $P "$E" 0050 307.35 309.50 311.20 313.10 315.00
echo "# entrepreneurs éduqués"; $P "$E" 0050 329.95 333.40 337.80; $P "$E" 0050 346.20 348.20
echo "# 40 000 / esclave"; $P "$E" 0050 383.95 386.50 390.90 392.90
echo "# process (début variable, fin 418)"; $P "$E" 0050 -418.0 407.20 409.40 412.00 413.20 415.40
echo "# aujourd'hui mon agence (début variable, fin 433.2)"; $P "$E" 0050 -433.20 425.40 427.30 429.10
echo "# au-delà de 3 heures"; $P "$E" 0050 434.80 437.00 440.30
echo "# ces process-là"; $P "$E" 0050 448.30 455.00 460.40 467.85
echo "# document (début variable, fin 495.1)"; $P "$E" 0050 -495.10 479.00 482.20 483.90
echo "# en message privé"; $P "$E" 0050 503.20 504.25
} < /dev/null
echo "ECOUTES V09 V10 FINIES"
