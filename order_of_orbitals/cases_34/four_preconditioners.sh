#!/bin/bash
# one.sh <case> <preconditioner>: first run, then moved atoms without and with restart files
D=/scratch/... source $D/env.sh; c=$1 pre=$2; X=/tmp/user_nmr115_four/$c.$pre
run(){ mkdir -p $X/$3; cd $X/$3; sed "/&LINRES/,/&END LINRES/s/PRECONDITIONER FULL_ALL/PRECONDITIONER $pre/" > run.inp
 [ -n "$4" ] && cp $X/$4/*.lr $X/$4/*.wfn . ; [ $2 = nofiles ] && { rm -f *.lr; sed -i 's/RESTART T$/RESTART F/' run.inp; }
 LD_LIBRARY_PATH=$D/runtime_$1:$LD_LIBRARY_PATH nice -n 10 mpirun --bind-to none -n 1 $D/runtime_$1/cp2k.psmp -i run.inp -o run.out > run.stdout 2>&1
 echo "$c $pre $3 $(grep -a 'solver converged in' run.out | awk '{s+=$6} END {print NR, s}') notconv $(grep -ac "didn't converge" run.out)" >> $D/four/result.txt; }
B=$D/bench/cases/$c; V="m0 p1"; [ $pre = FULL_ALL ] && V="m0 p1 p2 p12"
for v in $V; do run $v first first.$v "" < $B/first_run/run.inp; done
for v in $V; do run $v files moved_files.$v first.$v < $B/restarted/run.inp; done
for v in m0 $([ $pre = FULL_ALL ] && echo p2); do run $v nofiles moved_nofiles.$v first.$v < $B/restarted/run.inp; done
