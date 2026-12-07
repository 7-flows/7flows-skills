#!/usr/bin/env bash
# Seeds the bistro's profile and the open Fitting with Claire K left at an earlier sitting.
set -euo pipefail
f="$(dirname "$0")/../_fixtures"
mkdir -p 7flows-notes/pieces
cp "$f/profile-bistro.md" 7flows-notes/profile.md
cp "$f/fitting-claire-ask.md" 7flows-notes/pieces/2026-11-30-fitting-claire-dubois.md
