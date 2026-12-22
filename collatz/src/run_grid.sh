#!/bin/bash
# Run the window grid for both worlds.  usage: run_grid.sh OUTDIR [nwin]
# Raw window records go to OUTDIR (large); summaries are produced by the analyze_* scripts.
set -e
OUT=${1:?outdir}; N=${2:-200000}
HERE=$(cd "$(dirname "$0")/.." && pwd)
mkdir -p "$OUT"
for K in 64 128 256 512 1024 2048 4096 8192 16384 32768 65536; do
  for L in 16 64 256; do
    n=$N; if [ "$K" -ge 65536 ]; then n=$((N/2)); fi
    for world in 1 -1; do
      tag=$([ "$world" = 1 ] && echo p || echo n)
      f="$OUT/${tag}_${K}_${L}.txt"
      if [ ! -s "$f.done" ]; then
        "$HERE/bin/win" $world $K $L $n 20261222 "$f" 2>/dev/null && echo ok > "$f.done"
        echo "$(date +%T) finished world=$world K=$K L=$L n=$n"
      fi
    done
  done
done
echo ALLDONE
