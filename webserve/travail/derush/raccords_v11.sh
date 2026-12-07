#!/bin/zsh
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage/webserve"
end=$((SECONDS+2700)); until grep -q "FILE 1 FINIE" travail/derush/file_1.log 2>/dev/null || [ $SECONDS -gt $end ]; do sleep 5; done
R="../webseve valeur tablette/kit_tab/raccord.py"; P=../work/.venv/bin/python
{
echo "# variante D : …en ligne, ils ont (1re prise) | 10, 15 fois (2e prise)"; $P "$R" 0051 144.22 146.60 152.85 150.33 150.37 150.41
echo "# variante B : …en ligne (coupé au ras) | Ils ont 10, 15 fois"; $P "$R" 0051 144.22 146.20 152.85 149.85
echo "# avancés | de notre génération"; $P "$R" 0051 82.70 85.55 93.60 91.55
echo "# etc. | C'est que les mecs"; $P "$R" 0051 121.0 124.85 129.0 126.80
echo "# tout arraché | sur les 40"; $P "$R" 0051 130.0 132.85 135.40 133.95
echo "# une semaine | sans que"; $P "$R" 0051 162.0 165.54 172.50 170.75
} < /dev/null
echo "RACCORDS V11 FINIS"
