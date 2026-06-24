#!/bin/bash
set -e
mkdir -p /logs/verifier
pytest /tests/test_outputs.py
echo 1 > /logs/verifier/reward.txt
