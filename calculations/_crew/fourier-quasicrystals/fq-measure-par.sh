#!/bin/zsh
# usage: fq-measure-par.sh SET   (resumable: skips a set whose capture finished)
cd "$(dirname "$0")/../wt"
PY=../files/.venv/bin/python
S=$1
OUT=calculations/fq-variance-constant/run-2026-10-27b-measure-$S.txt
if [ -f $OUT ] && grep -q "  wall" $OUT; then echo "$S already done"; exit 0; fi
[ -f $OUT ] && mv $OUT ../files/interrupted-$S-$(date +%H%M%S).txt
{ echo "# calculations run capture - topic: fq-variance-constant (measurement, set $S, Amendment A)"; echo "# $(date +%F) | corpus: v$(cat VERSION) | session branch: $(git branch --show-current)"; $PY -c "import sys,numpy,scipy;print('# python',sys.version.split()[0],'/ numpy',numpy.__version__,'/ scipy',scipy.__version__)"; echo "# cmd: python3 calculations/fq-variance-constant/measure.py $S"; echo; caffeinate -i $PY -u calculations/fq-variance-constant/measure.py $S 2>&1; } > $OUT
echo "$S finished" >> ../files/fq-measure-par.done
