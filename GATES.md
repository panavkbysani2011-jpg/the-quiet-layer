# Gates: The Quiet Layer High-Quality /unlazy Audit & Deploy

OWNS: assets/**, index.html, sw.js, tests_e2e/**

Scope: Complete optical layout, design system, adaptive telemetry/planner engine, verification gates, and live Firebase Hosting deployment for The Quiet Layer.

- [x] G1: Build web bundle and pass catalogue structural cross-checker (143 tactics, 75 companies, 0 structural failures)
  CHECK: D:\AppData\Programs\Python\Python313\python.exe make-web.py
  EXPECT: wrote D:\Personal Project\PP\workspace-01a17641-5e43-7c77-b5c7-a99ec71f1ba0\web with 14 top level entries
  EVIDENCE: automatic-evidence=v1; definition-sha256=8122ddc41061e234f1b26f1f81c2f84f31e35a39940a521dc77c8bebf1afa7d8; exit=0; EXPECT=matched; output-sha256=c32c5d8c91ad6a01ca4d402745b8f2d7a247c51b89251e08b2bbd94c3d9d4d97; output-bytes=957; shell=C:\WINDOWS\system32\cmd.exe; cwd=D:\Personal Project\PP\workspace-01a17641-5e43-7c77-b5c7-a99ec71f1ba0; path=a22ccaf9d3dc/48 entries

- [x] G2: Pass W5 security and static structure gate (T59, T60, T60b, T58b, T26, T65, T23, T53)
  CHECK: D:\AppData\Programs\Python\Python313\python.exe verify_w5.py
  EXPECT: W5 static gate: PASS
  EVIDENCE: automatic-evidence=v1; definition-sha256=4d1565e63a0976d676ec81eca14998cd1d537e7173f3361c6c2855ab35694c1d; exit=0; EXPECT=matched; output-sha256=1007f78f425013ac18819e94dda1c7b1a02e38a06d61fd06fa82dc1423e36c00; output-bytes=473; shell=C:\WINDOWS\system32\cmd.exe; cwd=D:\Personal Project\PP\workspace-01a17641-5e43-7c77-b5c7-a99ec71f1ba0; path=a22ccaf9d3dc/48 entries

- [x] G3: Render all 18 SPA routes cleanly with zero console errors
  CHECK: D:\AppData\Programs\Python\Python313\python.exe verify_shell.py
  EXPECT: shell render gate: 18 of 18 routes load and paint, no console errors.
  EVIDENCE: automatic-evidence=v1; definition-sha256=40ad2834de13ad2a113e07f160f73c1f23dcd007e3fe8c46b889e5a71a0af599; exit=0; EXPECT=matched; output-sha256=d85bb8c042db853da3f3ef605ef12cf9bbabcaaf77f57dc1f9fe554b90b53247; output-bytes=1814; shell=C:\WINDOWS\system32\cmd.exe; cwd=D:\Personal Project\PP\workspace-01a17641-5e43-7c77-b5c7-a99ec71f1ba0; path=a22ccaf9d3dc/48 entries

- [x] G4: Verify simulator telemetry accuracy across 150 runs / 30 simulators with zero discrepancies
  CHECK: D:\AppData\Programs\Python\Python313\python.exe simulator\verify_telemetry.py
  EXPECT: RESULT: 150 runs across 30 sims, 0 discrepancies.
  EVIDENCE: automatic-evidence=v1; definition-sha256=d70a07950205ef7fcb60ff779e7e61ffffe1e9df5022fc9ec1e39749f3317531; exit=0; EXPECT=matched; output-sha256=ad87b391dea0efdcbbe82b8898ab47ff1a641fc3721674c9a07fdbc15c183a39; output-bytes=15059; shell=C:\WINDOWS\system32\cmd.exe; cwd=D:\Personal Project\PP\workspace-01a17641-5e43-7c77-b5c7-a99ec71f1ba0; path=a22ccaf9d3dc/48 entries

- [x] G5: Verify IB write-up checks pass (0 em/en dashes, page count, prose checks)
  CHECK: D:\AppData\Programs\Python\Python313\python.exe writeup\verify.py
  EXPECT: RESULT: pass
  EVIDENCE: automatic-evidence=v1; definition-sha256=94bbad6e382cad4a36e248a6678384bcfa421319b5b847f781ee02edcee37be5; exit=0; EXPECT=matched; output-sha256=d22b653c5586234239cbe544f605916be03b62b1c37f1522ace63b04d5029ce8; output-bytes=739; shell=C:\WINDOWS\system32\cmd.exe; cwd=D:\Personal Project\PP\workspace-01a17641-5e43-7c77-b5c7-a99ec71f1ba0; path=a22ccaf9d3dc/48 entries

- [x] G6: Pass Playwright E2E smoke suite (14 tests covering contrast, muted font floor, anti-slop, mobile, sims)
  CHECK: D:\AppData\Programs\Python\Python313\python.exe tests_e2e\run_e2e.py -m smoke
  EXPECT: 14 passed, 8 deselected
  EVIDENCE: automatic-evidence=v1; definition-sha256=b6fd64071ba6ac279aa0526617e6597b9bee9b116550abd8ffdaeb4ba70af13c; exit=0; EXPECT=matched; output-sha256=a6fa72b2f057c8ff0b1a3606016a4fc6fa0e97896323f067f74de850b4d50002; output-bytes=494; shell=C:\WINDOWS\system32\cmd.exe; cwd=D:\Personal Project\PP\workspace-01a17641-5e43-7c77-b5c7-a99ec71f1ba0; path=a22ccaf9d3dc/48 entries

- [x] G7: Pass Playwright E2E feature suite (8 tests covering Chart lifecycle, steppers, catalog sort/compare, companies, report bug, wrapped, sidebar overlap/collapse, mobile 375px)
  CHECK: D:\AppData\Programs\Python\Python313\python.exe -m pytest tests_e2e\test_v6_features.py -v
  EXPECT: 8 passed
  EVIDENCE: automatic-evidence=v1; definition-sha256=41dcc6b3ef1fc5405b3658d6e31f6db9836434f598c3ba455e1e10a624e516f8; exit=0; EXPECT=matched; output-sha256=69756918b343e0925ff07f563ed64d42c24556d1c97981ee8d662b461073af91; output-bytes=1193; shell=C:\WINDOWS\system32\cmd.exe; cwd=D:\Personal Project\PP\workspace-01a17641-5e43-7c77-b5c7-a99ec71f1ba0; path=a22ccaf9d3dc/48 entries

- [x] G8: Deploy built web/ bundle to Firebase Hosting project-773ba
  CHECK: firebase deploy --only hosting --project project-773ba --non-interactive
  EXPECT: Deploy complete!
  CWD: web
  EVIDENCE: automatic-evidence=v1; definition-sha256=340938617a688b1a17ea67bcdaf683846546a682a2bb297d9aaaa79910eedba4; exit=0; EXPECT=matched; output-sha256=29d07e9de5c86b522c0740292c6f7118365b6ffec9e6610b5da0cd2db8f6c566; output-bytes=678; shell=C:\WINDOWS\system32\cmd.exe; cwd=D:\Personal Project\PP\workspace-01a17641-5e43-7c77-b5c7-a99ec71f1ba0\web; path=a22ccaf9d3dc/48 entries
