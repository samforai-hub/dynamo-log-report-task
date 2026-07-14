#!/bin/bash

cd /tests
python3 -m pytest test_outputs.py -v --json-report --json-report-file=/logs/verifier/ctrf.json

if [ $? -eq 0 ]; then
    echo "1.0" > /logs/verifier/reward.txt
    exit 0
else
    echo "0.0" > /logs/verifier/reward.txt
    exit 1
fi