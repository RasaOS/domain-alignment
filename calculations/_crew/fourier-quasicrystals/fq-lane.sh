#!/bin/zsh
cd "$(dirname "$0")"
for S in "$@"; do ./fq-measure-par.sh $S >> fq-measure-par-$S.log 2>&1; done
