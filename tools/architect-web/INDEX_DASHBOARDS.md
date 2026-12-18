# ARCHITECT-WEB v1.0 | Dashboard recovery, 2026-12-18

Preserve the Phoenix Pro drawer in MatchPoint-OS apps/matchpoint-website/index.html for comparison. Its dashboard-slide-1 (lines 5295–5827) is distinct from the in-page #dashboard demo and the AO 2022 player. The standalone website main drawer differs in its video URL (assets/video/logo.mp4 vs videos/match_demo.mp4). Public https://matchpointsystems.org/ showed both working-demo and live-demo labels during review. Several builds share them. Verify deployment commit or served HTML and script hashes before selecting a release.

The Hive fusion page, Deck2 netlify_deploy and March 29 website share Git blob e48cd258f. December OS snapshot 5a59a8f3d also has inline v9 spokes. Preserve the independent React roots and compare their mounted code separately. No runtime validation or deployment inference from text matches.

## Saved examples

UTC upload times are distinct from authorship and deployment. Raw Git blob prefixes below distinguish line endings.

| UTC | File | Blob | Comparison |
|---|---|---|---|
|2026-12-16T02:36|index(6).html|3b15f1f88|Standalone Command Center, LF match to OS|
|2026-12-16T01:28|index(5).html|654d226e8|Unified with aegis-unified.js|
|2026-12-16T01:28|index(4).html|654d226e8|Unified with aegis-unified.js|
|2026-12-16T01:18|index(3).html|5a59a8f3d|Exact OS website and Phoenix Parent copy|
|2026-12-16T01:18|index(2).html|5a59a8f3d|Exact OS website and Phoenix Parent copy|
|2026-12-12T12:20|index(1).html|5a59a8f3d|Exact OS website and Phoenix Parent copy|
|2026-12-12T12:16|index.html|5dcafb240|Phoenix drawer|
|2026-07-12T04:14|index.html|906565fae|LF match to standalone website main|

Also preserve MatchPoint_AEGIS_Unified_V2_Phase2.zip (Dec 16 02:05 UTC), overlay/index.html ff00ef7d3 with tactical-wheel.js and AO panel. Phoenix v3.1 index 262604f3d is a small mount shell.

## Git snapshot inventory

59 readable observations, 38 distinct Git blobs. Dates are snapshot times in UTC. Markers are static strings, including possible inactive code. Blank dates are unknown. History sampling and capped file lists limit completeness. Failed paths may have been removed, renamed or inaccessible. Local-only BCKUPindex.html remains unverified.

|Snapshot|Source|Blob prefix|Markers|
|---|---|---|---|
|2026-12-16T03:33|[MatchPoint-OS / apps/aegis-command-center/index.html](https://github.com/matt2t6/MatchPoint-OS/blob/d4bc84bef2723f7d4cae6ff65a15aea3dc2b2474/apps/aegis-command-center/index.html)|663fc3bec683|AEGIS|
|2026-12-16T03:33|[MatchPoint-OS / apps/matchpoint-website/index.html](https://github.com/matt2t6/MatchPoint-OS/blob/d4bc84bef2723f7d4cae6ff65a15aea3dc2b2474/apps/matchpoint-website/index.html)|5a59a8f3d2e6|drawer, Working, Watch, AO panel, v9, dashboard, AEGIS|
|2026-10-06T08:50|[The-Hive / matchpoint-pitch-deck/index.html](https://github.com/matt2t6/The-Hive/blob/34df0c12b4ccb158d3a8be4c5e682a3d1876ef63/matchpoint-pitch-deck/index.html)|8f301ddd6369|—|
|2026-10-06T08:50|[The-Hive / MatchPoint-Deck2/BCKPindex.html](https://github.com/matt2t6/The-Hive/blob/34df0c12b4ccb158d3a8be4c5e682a3d1876ef63/MatchPoint-Deck2/BCKPindex.html)|8832cbb1f3d8|dashboard|
|2026-10-06T08:50|[The-Hive / experiments/matchpoint-prototype/fusion/index.html](https://github.com/matt2t6/The-Hive/blob/34df0c12b4ccb158d3a8be4c5e682a3d1876ef63/experiments/matchpoint-prototype/fusion/index.html)|e48cd258f926|drawer, Working, Watch, AO panel, dashboard, AEGIS|
|2026-10-06T08:50|[The-Hive / MatchPoint-Deck2/coaching personas/matchpoint-dashboard/BackUpIndex.html](https://github.com/matt2t6/The-Hive/blob/34df0c12b4ccb158d3a8be4c5e682a3d1876ef63/MatchPoint-Deck2/coaching%20personas/matchpoint-dashboard/BackUpIndex.html)|4d5fa3930289|—|
|2026-10-06T08:50|[The-Hive / MatchPoint-Deck2/src/EXTRAindex.html](https://github.com/matt2t6/The-Hive/blob/34df0c12b4ccb158d3a8be4c5e682a3d1876ef63/MatchPoint-Deck2/src/EXTRAindex.html)|9a29c57fc41e|dashboard|
|2026-10-06T06:43|[The-Hive / matchpoint-pitch-deck/index.html](https://github.com/matt2t6/The-Hive/blob/469927cc4862f9545f3e71d56afacc2e08965602/matchpoint-pitch-deck/index.html)|fdd8ed9b6eda|—|
|2026-10-05T05:25|[The-Hive / matchpoint-pitch-deck/index.html](https://github.com/matt2t6/The-Hive/blob/68a64e6d9c9242b30535eaab80b4f1b813c6f9f9/matchpoint-pitch-deck/index.html)|b759add6578d|—|
|2026-09-26T14:25|[The-Hive / matchpoint-pitch-deck/index.html](https://github.com/matt2t6/The-Hive/blob/bfc5ea09db716ebf6b2ecb297d47f40b7f7745a5/matchpoint-pitch-deck/index.html)|6dd79f1aed14|—|
|2026-09-26T13:34|[The-Hive / matchpoint-pitch-deck/index.html](https://github.com/matt2t6/The-Hive/blob/26ce0a4ab7ab190b7f8e26464cb859ff1b80643b/matchpoint-pitch-deck/index.html)|7737e9e18fea|—|
|2026-09-26T13:00|[The-Hive / matchpoint-pitch-deck/index.html](https://github.com/matt2t6/The-Hive/blob/5c50934a9f47b85d98be2576b82237d4dd8cd7ff/matchpoint-pitch-deck/index.html)|a76e2884d380|—|
|2026-09-26T12:49|[The-Hive / matchpoint-pitch-deck/index.html](https://github.com/matt2t6/The-Hive/blob/edfecc17918839c440ec33d450436b7dcaa8578b/matchpoint-pitch-deck/index.html)|ae3ccbec55aa|—|
|2026-09-26T12:40|[The-Hive / matchpoint-pitch-deck/index.html](https://github.com/matt2t6/The-Hive/blob/027e3ae3890be86ec03cf65c8985022f6d9f8b94/matchpoint-pitch-deck/index.html)|c799f8a79348|—|
|2026-09-26T12:17|[The-Hive / matchpoint-pitch-deck/index.html](https://github.com/matt2t6/The-Hive/blob/3219fde24c696132548bc1855da05249862d39db/matchpoint-pitch-deck/index.html)|df0b42a911b8|—|
|2026-08-08T02:31|[The-Hive / MatchPoint-Deck2/BCKPindex.html](https://github.com/matt2t6/The-Hive/blob/4f41e7fc837f0336caceb0b4e92b2de4b8c55ee5/MatchPoint-Deck2/BCKPindex.html)|8832cbb1f3d8|dashboard|
|2026-08-03T10:37|[The-Hive / experiments/matchpoint-prototype/fusion/aegis-ui/index.html](https://github.com/matt2t6/The-Hive/blob/d48071026ccc0444f6c8b3e1ab5b007f874d5c27/experiments/matchpoint-prototype/fusion/aegis-ui/index.html)|a1af2bd8b2dc|AO panel, dashboard, AEGIS|
|2026-08-03T00:06|[The-Hive / MatchPoint-Deck2/BCKPindex.html](https://github.com/matt2t6/The-Hive/blob/5913f02d9752759178c0c403c96055c636ef4f80/MatchPoint-Deck2/BCKPindex.html)|8832cbb1f3d8|dashboard|
|2026-08-01T20:47|[The-Hive / matchpoint-ai-sandbox/src-mirror/matchpoint/proto_type/fusion/aegis-ui/index.html](https://github.com/matt2t6/The-Hive/blob/91405c158f440d43b2eecc46ca5e865729976ae9/matchpoint-ai-sandbox/src-mirror/matchpoint/proto_type/fusion/aegis-ui/index.html)|a1af2bd8b2dc|AO panel, dashboard, AEGIS|
|2026-07-12T07:02|[matchpoint-website / index.html](https://github.com/matt2t6/matchpoint-website/blob/c983f0cd559c50f7a4f5c3a496619db1792c55c6/index.html)|a3f659d304a9|drawer, AO panel, Start, dashboard, AEGIS|
|2026-07-07T04:35|[MatchPoint-Deck2 / index.html](https://github.com/matt2t6/MatchPoint-Deck2/blob/4182f304b7031f494a1b907d95394af64b59f498/index.html)|e727f48414fa|drawer, Working, Watch, AO panel, dashboard, AEGIS|
|2026-07-07T04:35|[MatchPoint-Deck2 / netlify_deploy/index.html](https://github.com/matt2t6/MatchPoint-Deck2/blob/4182f304b7031f494a1b907d95394af64b59f498/netlify_deploy/index.html)|aa8fa16d7b87|drawer, Watch, AO panel, dashboard, AEGIS|
|2026-07-07T04:35|[MatchPoint-Deck2 / dist/index.html](https://github.com/matt2t6/MatchPoint-Deck2/blob/4182f304b7031f494a1b907d95394af64b59f498/dist/index.html)|c067acaf5a50|drawer, dashboard, AEGIS|
|2026-07-07T04:35|[MatchPoint-Deck2 / indexBKUP.html](https://github.com/matt2t6/MatchPoint-Deck2/blob/4182f304b7031f494a1b907d95394af64b59f498/indexBKUP.html)|d9d746448528|drawer, dashboard, AEGIS|
|2026-07-07T04:35|[MatchPoint-Deck2 / indexMETRICS.html](https://github.com/matt2t6/MatchPoint-Deck2/blob/4182f304b7031f494a1b907d95394af64b59f498/indexMETRICS.html)|7b4cafb622f4|dashboard|
|2026-07-07T04:35|[MatchPoint-Deck2 / indexwithhero.html](https://github.com/matt2t6/MatchPoint-Deck2/blob/4182f304b7031f494a1b907d95394af64b59f498/indexwithhero.html)|dd8f166a4bee|dashboard|
|2026-07-07T04:35|[MatchPoint-Deck2 / matchpoint/matchpoint/frontend/index.html](https://github.com/matt2t6/MatchPoint-Deck2/blob/4182f304b7031f494a1b907d95394af64b59f498/matchpoint/matchpoint/frontend/index.html)|f1a57c93222f|AEGIS|
|2026-07-07T04:35|[MatchPoint-Deck2 / src/EXTRAindex.html](https://github.com/matt2t6/MatchPoint-Deck2/blob/4182f304b7031f494a1b907d95394af64b59f498/src/EXTRAindex.html)|9a29c57fc41e|dashboard|
|2026-07-07T04:35|[MatchPoint-Deck2 / BCKPindex.html](https://github.com/matt2t6/MatchPoint-Deck2/blob/4182f304b7031f494a1b907d95394af64b59f498/BCKPindex.html)|8832cbb1f3d8|dashboard|
|2026-05-27T20:21|[matchpoint-ai-sandboxMERGE / TASKS/index.html](https://github.com/matt2t6/matchpoint-ai-sandboxMERGE/blob/24996b4b57e3d02980feebf74d8ace42584ad4d3/TASKS/index.html)|e38a5966c145|drawer, Working, Watch, AO panel, dashboard, AEGIS|
|2026-04-08T07:59|[matchpoint-website / index.html](https://github.com/matt2t6/matchpoint-website/blob/ff0ebef18850dc27c619a30e93f974af68ab575a/index.html)|dce866374604|drawer, Working, Watch, AO panel, dashboard, AEGIS|
|2026-04-08T04:32|[matchpoint-website / index.html](https://github.com/matt2t6/matchpoint-website/blob/bd3a719318c7791d6b3156cc1f8ec0f38788b741/index.html)|856cff829f77|drawer, Working, Watch, AO panel, dashboard, AEGIS|
|2026-04-08T01:59|[matchpoint-website / index.html](https://github.com/matt2t6/matchpoint-website/blob/a552b692d519c3e086304b0ac732a6b47028e491/index.html)|ae5a308e80f5|drawer, Working, Watch, AO panel, dashboard, AEGIS|
|2026-03-29T13:10|[matchpoint-website / index.html](https://github.com/matt2t6/matchpoint-website/blob/0d34e0ac5a6b763a341626f1d12bb07f26e7f5ae/index.html)|e48cd258f926|drawer, Working, Watch, AO panel, dashboard, AEGIS|
|2026-03-29T13:04|[matchpoint-website / index.html](https://github.com/matt2t6/matchpoint-website/blob/a7d9adf2aa0045945f1b0c40a0d8a75ef54b96b3/index.html)|3ce5b83331f8|drawer, Watch, AO panel, dashboard, AEGIS|
|2026-03-24T01:48|[matchpoint-website / index.html](https://github.com/matt2t6/matchpoint-website/blob/4d754cb0cd25921a9cce206797c1d348dd1cf666/index.html)|aa8fa16d7b87|drawer, Watch, AO panel, dashboard, AEGIS|
|2026-03-24T01:37|[MatchPoint-Deck2 / netlify_deploy/index.html](https://github.com/matt2t6/MatchPoint-Deck2/blob/ec776aef7606a8b4c34aa49df9470c21893bcf48/netlify_deploy/index.html)|aa8fa16d7b87|drawer, Watch, AO panel, dashboard, AEGIS|
|2026-03-24T00:55|[MatchPoint-Deck2 / netlify_deploy/index.html](https://github.com/matt2t6/MatchPoint-Deck2/blob/4e0b6151e9af3be15ff75564a4c86ec1c514c84a/netlify_deploy/index.html)|e48cd258f926|drawer, Working, Watch, AO panel, dashboard, AEGIS|
|2026-03-24T00:36|[MatchPoint-Deck2 / netlify_deploy/index.html](https://github.com/matt2t6/MatchPoint-Deck2/blob/fdea1a1256befe38b579e950ea842b9f14b3d155/netlify_deploy/index.html)|53514beef398|drawer, dashboard, AEGIS|
|2026-03-23T20:51|[MatchPoint-Deck2 / netlify_deploy/index.html](https://github.com/matt2t6/MatchPoint-Deck2/blob/36fe05d9be31f2767ee651d8dd239da4fd8a50f3/netlify_deploy/index.html)|c63ef7eae55e|drawer, dashboard, AEGIS|
|2026-03-23T20:46|[MatchPoint-Deck2 / netlify_deploy/index.html](https://github.com/matt2t6/MatchPoint-Deck2/blob/5d0fe34af4eb0d93eac603d95816dc9883acc002/netlify_deploy/index.html)|d7b64bcc3a02|drawer, dashboard, AEGIS|
|2026-03-23T20:37|[MatchPoint-Deck2 / index.html](https://github.com/matt2t6/MatchPoint-Deck2/blob/16f6a9ac260013f187b5629d47822b908bf6d319/index.html)|3af5ecd62c50|—|
|2026-03-23T17:53|[MatchPoint-Deck2 / netlify_deploy/index.html](https://github.com/matt2t6/MatchPoint-Deck2/blob/303f50119b116315249695aa793d026793d3bdeb/netlify_deploy/index.html)|96216a555c86|drawer, dashboard, AEGIS|
|2026-03-23T17:48|[MatchPoint-Deck2 / index.html](https://github.com/matt2t6/MatchPoint-Deck2/blob/569c07a23714f6a5e741958fca96d0e783db005e/index.html)|bf2663aeda89|drawer, dashboard, AEGIS|
|2026-03-23T14:17|[MatchPoint-Deck2 / netlify_deploy/index.html](https://github.com/matt2t6/MatchPoint-Deck2/blob/0335a1845fe897bf08b31427782937ded368294b/netlify_deploy/index.html)|fbbb6bf8111c|drawer, dashboard, AEGIS|
|2026-03-22T23:41|[MatchPoint-Deck2 / netlify_deploy/index.html](https://github.com/matt2t6/MatchPoint-Deck2/blob/e26a9109a4d34474592d95c5b02d3f8bbaf73dc7/netlify_deploy/index.html)|53514beef398|drawer, dashboard, AEGIS|
|2026-03-22T22:43|[MatchPoint-Deck2 / dist/index.html](https://github.com/matt2t6/MatchPoint-Deck2/blob/3bb1adb8f044df66fbe1a74532d3dbd2221f8525/dist/index.html)|c067acaf5a50|drawer, dashboard, AEGIS|
|2026-03-22T22:43|[MatchPoint-Deck2 / index.html](https://github.com/matt2t6/MatchPoint-Deck2/blob/3bb1adb8f044df66fbe1a74532d3dbd2221f8525/index.html)|53514beef398|drawer, dashboard, AEGIS|
|2026-03-22T22:43|[MatchPoint-Deck2 / indexBKUP.html](https://github.com/matt2t6/MatchPoint-Deck2/blob/3bb1adb8f044df66fbe1a74532d3dbd2221f8525/indexBKUP.html)|d9d746448528|drawer, dashboard, AEGIS|
|2026-03-22T22:43|[MatchPoint-Deck2 / indexMETRICS.html](https://github.com/matt2t6/MatchPoint-Deck2/blob/3bb1adb8f044df66fbe1a74532d3dbd2221f8525/indexMETRICS.html)|7b4cafb622f4|dashboard|
|2026-03-22T22:43|[MatchPoint-Deck2 / indexwithhero.html](https://github.com/matt2t6/MatchPoint-Deck2/blob/3bb1adb8f044df66fbe1a74532d3dbd2221f8525/indexwithhero.html)|dd8f166a4bee|dashboard|
|2026-03-22T22:43|[MatchPoint-Deck2 / matchpoint/matchpoint/frontend/index.html](https://github.com/matt2t6/MatchPoint-Deck2/blob/3bb1adb8f044df66fbe1a74532d3dbd2221f8525/matchpoint/matchpoint/frontend/index.html)|f1a57c93222f|AEGIS|
|2026-03-22T22:43|[MatchPoint-Deck2 / src/EXTRAindex.html](https://github.com/matt2t6/MatchPoint-Deck2/blob/3bb1adb8f044df66fbe1a74532d3dbd2221f8525/src/EXTRAindex.html)|9a29c57fc41e|dashboard|
|2026-01-05T05:19|[MatchPoint-Deck2 / BCKPindex.html](https://github.com/matt2t6/MatchPoint-Deck2/blob/173efde8d3b3a169a66ee10c80112205e25661ee/BCKPindex.html)|8832cbb1f3d8|dashboard|
|2025-12-24T07:35|[matchpoint-dashboard / public/index.html](https://github.com/matt2t6/matchpoint-dashboard/blob/cbc7e49303b05df090eb1e1533de54907ffc32d7/public/index.html)|aa069f27cbd9|—|
|2025-07-01T14:27|[matchpoint-dashboard / public/index.html](https://github.com/matt2t6/matchpoint-dashboard/blob/562208a19d40184698c0843c71f1e5d7aaa1b15a/public/index.html)|aa069f27cbd9|—|
||[MatchPoint-Deck2 / index.html](https://github.com/matt2t6/MatchPoint-Deck2/blob/backup/SOT-FINAL/index.html)|3af5ecd62c50|—|
||[MatchPoint-Deck2 / index.html](https://github.com/matt2t6/MatchPoint-Deck2/blob/backup/SOT-LOCKED/index.html)|3af5ecd62c50|—|
||[MatchPoint-Deck2 / index.html](https://github.com/matt2t6/MatchPoint-Deck2/blob/backup/v8.3-pre-fix/index.html)|f62525f7ecb7|drawer, Working, Watch, AO panel, dashboard, AEGIS|

## Unreadable probes

- The-Hive @ 2f1d02c20dda603f3802a68454aac574adb26a94 / experiments/matchpoint-prototype/fusion/aegis-ui/index.html
- The-Hive @ 9183a24730a4c475881bd6f9e814e682114cb645 / MatchPoint-Deck2/BCKPindex.html
- matchpoint-ai-sandboxMERGE @ 0ad9d976197255baccd2607e44ca39b06b5b60c9 / TASKS/index.html
- matchpoint-aegis-audit @ 2eb04c390d262bb25bffde134836f3f962eee825 / index.html
- matchpoint-dashboard @ cbc7e49303b05df090eb1e1533de54907ffc32d7 / index.html
- The-Hive @ 34df0c12b4ccb158d3a8be4c5e682a3d1876ef63 / index.html
- The-Hive @ 34df0c12b4ccb158d3a8be4c5e682a3d1876ef63 / experiments/matchpoint-prototype/fusion/aegis-ui/index.html
- The-Hive @ 34df0c12b4ccb158d3a8be4c5e682a3d1876ef63 / matchpoint-ai-sandbox/src-mirror/matchpoint/proto_type/fusion/aegis-ui/index.html
- MatchPoint @ f37823498387d78cc71ca78500dfc6e40093fed6 / index.html
- MatchPoint-OS @ d4bc84bef2723f7d4cae6ff65a15aea3dc2b2474 / index.html
- matchpoint-pitch-deck @ 3351c9277a182bafb835d8009dea93cb96fb1625 / index.html
- matchpoint-ai-sandboxMERGE @ 0ad9d976197255baccd2607e44ca39b06b5b60c9 / index.html
- MatchPoint-Pipeline @ b7056a10da3056fe31164fba74b3bdc2e8643a5a / index.html
