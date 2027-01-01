# first.sh <build> <system> <ranks> <threads>: NMR from scratch
D=/scratch/... source $D/env.sh; export OMP_NUM_THREADS=$4
w=$D/real/first_$2.$1; mkdir -p $w; cd $w; cp ../$2.inp run.inp
LD_LIBRARY_PATH=$D/runtime_$1:$LD_LIBRARY_PATH nice -n 10 mpirun --bind-to none -n $3 $D/runtime_$1/cp2k.psmp -i run.inp -o run.out > run.stdout 2>&1
