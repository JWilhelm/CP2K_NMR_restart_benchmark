#!/bin/bash -l
#SBATCH --account=<project>
#SBATCH --partition=normal
#SBATCH --ntasks-per-node=64
#SBATCH --cpus-per-task=2
#SBATCH --exclusive
#SBATCH --time=02:00:00
#SBATCH --job-name=nmr_scale
#SBATCH --output=scale_%j.log
# quartz, 72 atoms, all electrons: NMR from scratch and restarted, with the current CP2K master and both changes
D=/scratch/... module --force purge; module load DefaultModules toolchain foss/2025b
export OMP_NUM_THREADS=2 OMP_PLACES=cores OMP_PROC_BIND=close OPENBLAS_NUM_THREADS=1 CP2K_DATA_DIR=$D/tree/data
S=quartz72; N=$SLURM_NNODES
run(){ w=$D/real/scale_$S.$N.$1.$2; rm -rf $w; mkdir -p $w; cd $w; cp $D/real/$S.inp run.inp; [ $2 = restart ] && { cp ../scale_$S.$N.$1.first/*.lr ../scale_$S.$N.$1.first/*.wfn .; sed -i 's/SCF_GUESS ATOMIC/SCF_GUESS RESTART/;s/RESTART F$/RESTART T/' run.inp; }
 LD_LIBRARY_PATH=$D/runtime_$1:$LD_LIBRARY_PATH srun --cpus-per-task=2 $D/runtime_$1/cp2k.psmp -i run.inp -o run.out > run.stdout 2>&1; echo "$1 $2 $(date +%T) $?"; }
for v in m0 p1 p2; do run $v first; done; run p1 restart; run m0 restart
