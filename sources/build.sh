#!/bin/sh
# Copyright (c) 2026 Zhalel Nurushev. MIT License (see LICENSE-MIT.txt).
# One command: UFO sources -> fonts/ttf (TTF) + fonts/webfonts (WOFF2). Requires: pip install -r ../requirements.txt
set -e
cd "$(dirname "$0")"
# Reproducible output: fixed head.modified unless the caller sets SOURCE_DATE_EPOCH
export SOURCE_DATE_EPOCH="${SOURCE_DATE_EPOCH:-1796947200}"
gftools builder config.yaml
python add_stat.py
