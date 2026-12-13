# Ablage im Repo (arbeitsbiene)
cd /home/claude/ki-system && rm -rf latein && cp -r ../latein . && rm -rf latein/plan/ab_zwischen latein/plan/ab_v2 && find latein -name "*.vor_feinarbeit*" -delete && git add -A && git commit -q -m "<Betreff>

Co-Authored-By: Claude Fable 5.2 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01RWRKSDMdprb2TsFNf8Fxnn" && git -c push.negotiate=true push -q origin latein && git log --oneline | head -1
Zweig: latein. Nie auf main. Rueckmeldung: nur die Commit-Kennung.
