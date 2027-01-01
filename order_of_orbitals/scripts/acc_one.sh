# acc_one.sh <build> <system> <ranks> <EPS ...>: same converged wavefunction, solver threshold varied
D=/scratch/... source $D/env.sh; v=$1 s=$2 n=$3; shift 3
for e in $*; do w=$D/real/acc/$s.$v.$e; rm -rf $w; mkdir -p $w; cd $w; cp ../../$s.inp run.inp
case $s in tempo_epr) cp ../../geo/tempo_geo-RESTART.wfn tempo-RESTART.wfn;; *) cp ../../first_$s.m0/*-RESTART.wfn .;; esac
sed -i "s/SCF_GUESS ATOMIC/SCF_GUESS RESTART/; /&LINRES/,/&CURRENT/{s/EPS 1.0E-6/EPS $e/;s/MAX_ITER 100/MAX_ITER 2000/}; s/^ *&RESTART$/        \&RESTART OFF/" run.inp
LD_LIBRARY_PATH=$D/runtime_$v:$LD_LIBRARY_PATH nice -n 10 mpirun --bind-to none -n $n $D/runtime_$v/cp2k.psmp -i run.inp -o run.out > run.stdout 2>&1; rm -f *.wfn* *.lr; done
