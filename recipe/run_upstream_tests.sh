#!/usr/bin/env bash

set -eux

jq -r '.packages.dev[]' recipe/meta.json | xargs -d '\n' conda install -y -q -c conda-forge
ln -sv src test_files
cd test_files
../recipe/run_test.sh typecheck # FIXME remove 'typecheck' argument with next uwtools release
