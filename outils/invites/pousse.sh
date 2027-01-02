# copie les rendus finis dans la branche medias-invites (temporaire) et pousse
cd /home/claude/med; for f in "$@"; do cp $f .; done; git add -A; git commit -qm "medias $(date +%H:%M)"; git push -q -u origin medias-invites 2>&1 | tail -3; git log --oneline -1
