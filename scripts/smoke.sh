#!/bin/sh
set -eu

cd "$(dirname "$0")/.."

image=${1:-calculator:ci}
tmp=$(mktemp -d)

trap 'rm -rf "$tmp"' EXIT
cp data/smoke.csv "$tmp/input.csv"

docker run --rm --user "$(id -u):$(id -g)" \
    --mount "type=bind,src=$tmp,dst=/batch" \
    "$image" /batch/input.csv /batch/actual.csv
python3 scripts/compare_csv.py data/smoke-expected.csv "$tmp/actual.csv"
