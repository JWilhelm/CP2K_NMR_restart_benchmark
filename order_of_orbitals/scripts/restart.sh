# restart.sh <build> <system> <ranks> <method of the localization: same|CRAZY>: NMR restarted from the finished run of the same build
D=/scratch/... source $D/env.sh; export OMP_NUM_THREADS=1
w=$D/real/restart_$2.$1.$4; rm -rf $w; mkdir -p $w; cp $D/real/first_$2.$1/*.lr $D/real/first_$2.$1/*.wfn $w; cd $w
sed 's/SCF_GUESS ATOMIC/SCF_GUESS RESTART/;s/RESTART F$/RESTART T/' ../$2.inp > run.inp; [ $4 = same ] || sed -i "s/^\( *\)&LOCALIZE.*/&\n\1  METHOD $4/" run.inp
LD_LIBRARY_PATH=$D/runtime_$1:$LD_LIBRARY_PATH nice -n 10 mpirun --bind-to none -n $3 $D/runtime_$1/cp2k.psmp -i run.inp -o run.out > run.stdout 2>&1
