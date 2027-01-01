#!/bin/bash -l
#SBATCH --account=<project>
#SBATCH --partition=normal
#SBATCH --nodes=1
#SBATCH --ntasks=128
#SBATCH --cpus-per-task=1
#SBATCH --mem=230G
#SBATCH --exclusive
#SBATCH --time=00:30:00
#SBATCH --job-name=nmr_time
#SBATCH --output=timing_%j.log
# all versions at the same time on one node of their own, 16 cores each
D=/scratch/... module --force purge; module load DefaultModules toolchain foss/2025b
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 CP2K_DATA_DIR=$D/tree/data
run(){ w=$D/real/timing_$2.$1.$3; rm -rf $w; mkdir -p $w; cd $w; cp $D/real/$2.inp run.inp
 if [ $3 = restart ]; then cp ../timing_$2.$1.first/*.lr ../timing_$2.$1.first/*.wfn .; sed -i 's/SCF_GUESS ATOMIC/SCF_GUESS RESTART/;s/RESTART F$/RESTART T/' run.inp; elif [ $2 = tempo_epr ]; then cp ../geo/tempo_geo-RESTART.wfn tempo-RESTART.wfn; fi
 LD_LIBRARY_PATH=$D/runtime_$1:$LD_LIBRARY_PATH srun --exact --mem=35G -n 16 -c 1 --cpu-bind=cores $D/runtime_$1/cp2k.psmp -i run.inp -o run.out > run.stdout 2>&1; }
for s in water32 tempo_epr; do for v in m0 p1; do ( run $v $s first; run $v $s restart ) & done; ( run p2 $s first ) & done; wait; echo DONE
