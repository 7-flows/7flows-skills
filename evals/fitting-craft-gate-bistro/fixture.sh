#!/usr/bin/env bash
# Seeds the profile and the Fitting K left at an earlier sitting.
set -euo pipefail
f="$(dirname "$0")/../_fixtures"
mkdir -p 7flows-notes/pieces
cp "$f/profile-bistro.md" 7flows-notes/profile.md
