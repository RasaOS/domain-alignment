#!/bin/zsh
cd "$(dirname "$0")/../wt"
PY=../files/.venv/bin/python
for S in Z Zs R0 R1 S1 S2 S6; do
  OUT=calculations/fq-variance-constant/run-2026-10-27-measure-$S.txt
  { echo "# calculations run capture - topic: fq-variance-constant (measurement, set $S)"; echo "# $(date +%F) | corpus: v$(cat VERSION) | session branch: $(git branch --show-current)"; $PY -c "import sys,numpy,scipy;print('# python',sys.version.split()[0],'/ numpy',numpy.__version__,'/ scipy',scipy.__version__)"; echo "# cmd: python3 calculations/fq-variance-constant/measure.py $S"; echo; $PY -u calculations/fq-variance-constant/measure.py $S 2>&1; } > $OUT
done
echo ALLDONE > ../files/fq-measure-chain.done
