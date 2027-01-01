#!/bin/bash
# cv1.sh <build> <input path below tests/QS> <eps or asis> <ranks>: value of a regtest, as it is or with the converged linear response solver
D=/scratch/... source $D/env.sh; v=$1 i=$2 e=$3 n=$4; export OMP_NUM_THREADS=1
w=/tmp/user_nmr115_cv/$v.$e.$n.$(basename $i .inp); rm -rf $w; mkdir -p $w; cd $w; cp -r $D/tree/tests/QS/$(dirname $i)/* .; f=$(basename $i)
if [ $e != asis ]; then sed -i "/&LINRES/,/&END LINRES/{/^ *EPS /d;/^ *MAX_ITER /d}" $f; sed -i "s/^\( *\)&LINRES.*/&\n\1  EPS $e\n\1  MAX_ITER 1000/" $f; fi
LD_LIBRARY_PATH=$D/runtime_$v:$LD_LIBRARY_PATH nice -n 10 mpirun --bind-to none -n $n $D/runtime_$v/cp2k.psmp $f > o.out 2>&1
echo "$i $v $e n=$n $(grep -aE 'CheckSum Shifts|EPR\|TOT:checksum|POLAR : CheckSum|CheckSum NICS|CheckSum Chi' o.out | tail -1 | awk '{print $NF}') it $(grep -a 'solver converged in' o.out | awk '{s+=$6} END {print NR, s+0}') notconv $(grep -ac "didn't converge" o.out) t $(grep -a '^ CP2K  ' o.out | awk '{print $NF}')" >> $D/cv.txt
