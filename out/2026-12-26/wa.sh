# wa.sh id ... : wait up to 45s until one of these agents has handed back
T=/tmp/claude-0/-home-user-alaskaaicarousels/66c6a441-f600-5b70-985e-0f123e889aee/tasks
for n in $(seq 1 15); do for i in "$@"; do tail -c 60000 $T/$i.output | grep -q '"name":"SubagentHandback"' && { echo "done $i"; h=1; }; done; [ "$h" ] && break; sleep 3; done; date +%T
