#!/usr/bin/env bash
# Seeds the profile and the closed Fitting K left at an earlier sitting.
set -euo pipefail
f="$(dirname "$0")/../_fixtures"
mkdir -p 7flows-notes/pieces
cp "$f/profile-salon.md" 7flows-notes/profile.md
cp "$f/fitting-ines-closed.md" 7flows-notes/pieces/2026-11-30-fitting-ines-moreau.md
