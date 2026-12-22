#!/bin/bash
# usage: run_all.sh <cp2k.psmp> <version> <cases at the same time> [case ...]   (2 MPI ranks per case)
here=$(cd "$(dirname "$0")" && pwd)
bin=$1; version=$2; n=$3; shift 3
cases=("$@"); [ ${#cases[@]} -eq 0 ] && cases=($(ls "$here/cases"))
printf '%s\n' "${cases[@]}" | xargs -P "$n" -I{} "$here/run_case.sh" "$bin" "$version" {}
echo ALL DONE
