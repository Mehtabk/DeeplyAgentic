#!/usr/bin/env bash
# Markdown link check using curl only. No third-party action.
# 404/410 and connection errors fail. 403/405/429 only warn.
# Hosts in ALLOW are skipped (they block bots).
# shortcut: regex URL extraction, not a markdown parser; use lychee if it gets noisy.
set -u
ALLOW='gartner\.com|microsoft\.com|linkedin\.com|lnkd\.in|salesforce\.com'
cd "$(git rev-parse --show-toplevel 2>/dev/null || pwd)"

urls=$(find . -name '*.md' -not -path './.git/*' -not -path './node_modules/*' -print0 \
  | xargs -0 grep -ohE 'https?://[^][:space:])>"`]+' \
  | sed -E 's/[.,;:]+$//' | sort -u | grep -Ev "^https?://([^/]*\.)?($ALLOW)(/|$)")

fail=0; warn=0
for u in $urls; do
  code=$(curl -s -o /dev/null -L -m 20 --retry 1 -A 'Mozilla/5.0 (link-check)' -w '%{http_code}' -I "$u") || code=000
  if [ "$code" = 405 ] || [ "$code" = 403 ] || [ "$code" = 000 ]; then
    # HEAD often refused; retry with GET
    code=$(curl -s -o /dev/null -L -m 20 -A 'Mozilla/5.0 (link-check)' -w '%{http_code}' "$u") || code=000
  fi
  case "$code" in
    2*|3*) ;;
    403|405|429) echo "::warning::$code $u"; warn=$((warn+1)) ;;
    *) echo "::error::$code $u"; fail=$((fail+1)) ;;
  esac
done
echo "checked $(echo "$urls" | wc -w) urls, $fail failed, $warn warnings"
[ "$fail" -eq 0 ]
