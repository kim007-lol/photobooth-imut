#!/bin/bash
cd "$(dirname "$0")"
(sleep 1 && open "http://localhost:5178") &
python3 serve.py 5178
