#!/bin/zsh
# Recherche Mixkit de TGC sans jamais tourner EN MÊME TEMPS qu'une autre session (BT Services, etc.) : Mixkit bloque les robots si
# deux recherches s'enchaînent -> notre mixkit.py est mis en pause (SIGSTOP) tant qu'un autre mixkit.py tourne, relancé ensuite.
# usage (racine) : zsh "client Rayan/tgc renovation/outils/mixkit_poli.sh" <sortie sans ext> theme1 theme2 …
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
autres() { pgrep -f "kit_motion/outils/mixkit\.py" | grep -v -x "$1" ; }
while [ -n "$(autres 0)" ]; do sleep 5; done
work/.venv/bin/python "client Rayan/kit_motion/outils/mixkit.py" chercher "$@" &
MOI=$!; GELE=0
while kill -0 $MOI 2>/dev/null; do
  if [ -n "$(autres $MOI)" ]; then [ $GELE = 0 ] && { kill -STOP $MOI; GELE=1; echo "pause (autre recherche) $(date +%T)"; }
  else [ $GELE = 1 ] && { kill -CONT $MOI; GELE=0; echo "reprise $(date +%T)"; }; fi
  sleep 2
done
wait $MOI; echo "fini $(date +%T) : $1"
