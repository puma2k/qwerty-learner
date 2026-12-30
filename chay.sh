#!/bin/sh
cd "$(dirname "$0")" || exit 1
[ -d node_modules/vite ] || npx --yes yarn@1.22.22 install --frozen-lockfile --ignore-scripts || exit 1
node node_modules/vite/bin/vite.js --port 5173 --open
