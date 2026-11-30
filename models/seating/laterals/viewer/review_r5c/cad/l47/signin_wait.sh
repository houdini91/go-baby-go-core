#!/usr/bin/env bash
# Background sign-in waiter (lane 47): every 120 s, read Chrome's cookie DBs (copies, read-only) and exit once a NEW onshape
# 'on'/'on-session-id' cookie appears after the start (= someone signed in). The lane then confirms with signedIn() once.
snap(){ for f in ~/.config/google-chrome/*/Cookies; do cp "$f" "$TMPD/c.db" 2>/dev/null && sqlite3 "$TMPD/c.db" "select max(creation_utc) from cookies where host_key like '%onshape.com' and name in ('on','on-session-id')"; done | sort -n | tail -1; }
TMPD=$(mktemp -d); b=$(snap); echo "base $b"
for i in $(seq 1 360); do sleep 120; n=$(snap); [ "${n:-0}" -gt "${b:-0}" ] && { echo "SIGNIN-CHANGE $n > $b after $((i*2)) min"; exit 0; }; done; echo TIMEOUT; exit 124
