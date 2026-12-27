p = "/home/user/alaskaaicarousels/out/2026-12-26/storyboard.md"
t = open(p).read()
R = [("No named Alaska sea, no Alaska project, no count of Alaska operators among the 64",
      "No named Alaska sea or project, and no Alaska count among the 64"),
     ("of active drilling rigs had a SEMS audit in the past three years`",
      "of active drilling rigs had a SEMS audit in three years`"),
     ("D, one window per operator.`", "D, one per operator.`"),
     ("Comments are due February 22nd, 2027, at regulations.gov, docket BSEE-2026-0331",
      "Comments are due February 22nd, 2027. Search BSEE-2026-0331 at regulations.gov.")]
for a, b in R:
    n = t.count(a); print(n, a[:40]); t = t.replace(a, b)
open(p, "w").write(t)
