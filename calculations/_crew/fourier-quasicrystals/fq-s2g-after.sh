#!/bin/zsh
cd "$(dirname "$0")"
until [ "$(grep -c finished fq-measure-par.done 2>/dev/null)" -ge 1 ]; do sleep 60; done
./fq-measure-par.sh S2g > fq-measure-par-S2g.log 2>&1
