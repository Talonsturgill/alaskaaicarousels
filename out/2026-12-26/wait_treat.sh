D=out/2026-12-26; O=$D/treatments
for n in $(seq 1 34); do ok=0
 python3 $D/save_last.py /tmp/claude-0/-home-user-alaskaaicarousels/66c6a441-f600-5b70-985e-0f123e889aee/tasks a518b21e7872b6df6 $O/treatment-1-systems-illustrator.md && ok=$((ok+1))
 python3 $D/save_last.py /tmp/claude-0/-home-user-alaskaaicarousels/66c6a441-f600-5b70-985e-0f123e889aee/tasks a5746aab1bb1d6f07 $O/treatment-2-data-journalist.md && ok=$((ok+1))
 python3 $D/save_last.py /tmp/claude-0/-home-user-alaskaaicarousels/66c6a441-f600-5b70-985e-0f123e889aee/tasks af188e339af088f40 $O/treatment-3-cinematographer.md && ok=$((ok+1))
 [ $ok = 3 ] && break; sleep 3
done > $D/treat.log 2>&1
tail -3 $D/treat.log; ls $O; cat $D/done/phase4_6a.txt 2>/dev/null
