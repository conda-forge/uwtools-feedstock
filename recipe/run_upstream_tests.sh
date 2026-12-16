#!/usr/bin/env bash

set -eux

jq -r '.packages.dev[]' recipe/meta.json | xargs -d '\n' conda install -y -q -c conda-forge
ln -sv src test_files
cd test_files
echo 'ignore = ["F402"]' >ruff.toml # FIXME temporary hack
../recipe/run_test.sh
