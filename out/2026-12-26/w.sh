# wait up to 58s for any named done file, then print those present
cd /home/user/alaskaaicarousels/out/2026-12-26/done
for n in $(seq 1 22); do for f in "$@"; do [ -s $f.txt ] && hit=1; done; [ "$hit" ] && break; sleep 2; done
for f in "$@"; do [ -s $f.txt ] && { echo "== $f"; cat $f.txt; }; done; true
