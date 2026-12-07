#!/usr/bin/env bash
# Seeds the bistro's profile K saved at the intake.
set -euo pipefail
f="$(dirname "$0")/../_fixtures"
mkdir -p 7flows-notes/pieces
cp "$f/profile-bistro.md" 7flows-notes/profile.md
