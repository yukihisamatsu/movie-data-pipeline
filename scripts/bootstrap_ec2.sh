#!/usr/bin/env bash
set -euo pipefail

sudo yum update -y
sudo yum install -y git python3

python3 -m pip install --upgrade pip

echo "OK: git=$(git --version)"
echo "OK: python=$(python3 --version)"
echo "OK: pip=$(python3 -m pip --version)"
