#!/usr/bin/env bash
# Render build command: ./render-build.sh
set -o errexit

pip install --upgrade pip
pip install -r requirements.txt
python manage.py collectstatic --no-input
python manage.py migrate --no-input
