#!/bin/bash
# usage: run_case.sh <cp2k.psmp> <version> <case>
# version = current_CP2K_master | pull_request; results go to runs/<version>/<case>/<run>/
bin=$1; version=$2; c=$3
here=$(cd "$(dirname "$0")" && pwd)
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
start () { (cd "$1" && nice -n 10 mpirun --bind-to none -n 2 "$bin" -i run.inp -o run.out > run.stdout 2>&1); }
out=$here/runs/$version/$c; rm -rf "$out"; mkdir -p "$out"
for r in first_run reference restarted; do mkdir -p "$out/$r"; cp "$here/cases/$c/$r/run.inp" "$out/$r/"; done
case $c in
  *stopped_in_dxp*)  # raise WALLTIME until the run is stopped while the responses to (dk-dl) x p are solved
    for w in $(seq 0.6 0.1 30); do
      sed "/^.GLOBAL/a WALLTIME $w" "$here/cases/$c/first_run/run.inp" > "$out/first_run/run.inp"
      rm -f "$out"/first_run/response* "$out/first_run/run.out"; start "$out/first_run"
      grep -q "dk-dl.*in dir" "$out/first_run/run.out" && grep -q "External stop" "$out/first_run/run.out" && break
    done;;
  *) start "$out/first_run";;
esac
find "$out/first_run" -name 'response*' ! -name '*.data' ! -name '*.bak*' ! -name '*.lr' -exec cp {} "$out/reference/" \;
start "$out/reference"
find "$out/first_run" -name 'response*' ! -name '*.data' ! -name '*.bak*' -exec cp {} "$out/restarted/" \;
case $c in
  *stopped_after_rxp*)  # the second calculation is stopped when the responses to p and r x p are written, then started again
    (cd "$out/restarted" && exec nice -n 10 mpirun --bind-to none -n 2 "$bin" -i run.inp -o run.out > run.stdout 2>&1) & pid=$!
    until [ "$(grep -c 'restart file <response-RESTART-nmr_rxp.lr>' "$out/restarted/run.out" 2>/dev/null)" = 3 ]; do sleep 0.02; done
    kill $pid; wait $pid; mv "$out/restarted/run.out" "$out/restarted/run_stopped.out"; rm -f "$out"/restarted/*.data;;
esac
start "$out/restarted"
find "$out" -name 'response*' ! -name '*.data' ! -name '*.ener' -delete
echo "$version $c done"
