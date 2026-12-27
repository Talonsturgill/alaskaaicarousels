for n in $(seq 1 55); do
 python3 out/2026-12-26/save_scout.py /tmp/claude-0/-home-user-alaskaaicarousels/66c6a441-f600-5b70-985e-0f123e889aee/tasks maritime=a49f61caa0ce466e5 science=aa45db50339c78a77 power=a982a55dda4557d04 policy=aaf1000aaa6c275da field=a4430839f3a5e7d3e community=ad7621a6f530f3f92 > out/2026-12-26/scouts.log
 grep -q none out/2026-12-26/scouts.log || break
 sleep 10
done
cat out/2026-12-26/scouts.log
