#!/bin/bash
# Copies the site to a temp folder the local preview server (port 8765) can read.
T=/private/tmp/claude-501/s/934405135546/scratchpad/site
mkdir -p "$T" && rsync -a --delete --exclude .git "$(cd "$(dirname "$0")/.." && pwd)/" "$T/"
