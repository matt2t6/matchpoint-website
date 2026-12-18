# ARCHITECT-WEB 1.0 • React dashboard revision recovery

## Decision

Preserve the public pitch and existing slide-out. Use The Hive as the reference for comparing React components, and Unified V2 Phase 2 as the website replay comparison. Neither has been promoted. No UI, runtime, dependency, production or hosting changes.

[Machine-readable inventory](react-inventory.json) records source hashes, commit locators, missing reads and archive hashes. Each GitHub path can be recovered with git show <commit>:<path> from the listed matt2t6 repository. Use raw bytes and SHA-256. Archive member names use normalized separators. The hashes are of the original bytes. No private source or media was copied into this repository.

## Comparison

| Source | Distinguishing evidence | Disposition |
|---|---|---|
| The-Hive 34df0c12b4ccb158d3a8be4c5e682a3d1876ef63, experiments/matchpoint-prototype/fusion/aegis-ui | App.tsx, 3D court, skeleton, tactical panels, intelligence, audio, pitch container and AO playback. All 45 selected non-public UI source/config files from AEGIS-Complete-Source.zip match GitHub exactly. All 61 successful App.tsx reads across 72 queried commits had the same hash. | Primary React comparison source. The archive lacks a package.json. Recover build metadata before attempting a clean build. A stable App hash does not imply unchanged components. |
| matchpoint-aegis-audit 2eb04c3 | Standalone AEGISDashboard with feed status, diagnostics, score, coach, serve radar, momentum and heatmap. Ten recovered TSX files across both commits. | Compare diagnostics. Root AEGISDashboard imports ../hooks/useAegisStream. Resolve original directory structure before reuse. |
| MatchPoint-Deck2 3bb1adb | Two nested frontend App.tsx files are identical. Playback, score, coaching and physical telemetry cards. Separate dashboard/app.jsx includes filtering and history controls and a placeholder logo. | Preserve both designs. Count the nested copies once. |
| matchpoint-dashboard e6b7daf | Coaching dashboard with routing and navigation. Earlier App.js variants and App.jsx coexist in history. | Adjacent coaching app. No established website mount. |
| matchpoint-website ef5ad0f | 31 historical JSX/TSX files from js/, including LiveDashboardEnhanced, TennisDashboard, PreseedDemoDashboard, EnterpriseMetricsDashboard and MainDashboard. Paths unavailable at subsequent sampled revisions. | Recover from ef5ad0f1a7eee4d3cfdf677f650eb53d6d1b9d31. Preserve for component comparison. |
| Phoenix Pro v3.1 and Parent Integration | Both archive App.jsx files and the separate App.jsx match exactly. Parent adds Replay.jsx and site integration. | Separate React lineage. Do not count identical app shells as independent revisions. |
| AEGIS Unified and Unified V2 Phase 2 | Website overlays using JS/CSS. V2 has MatchFlow replay, a metrology adapter, tactical wheel, and AO panel. Its reconciliation file uses the OS homepage blob 5a59a8f3 as uploaded input, differing from standalone a3f659d3. | Preserve both. Avoid replacing index.html wholesale. Phase 3 instructions recovered, no finished Phase 3 package established. |
| aegis_phase1 and matchpoint-visual-runtime-phase1 | Python policy and JS clock, heatmap and trajectory utilities respectively. | Supporting artifacts, excluded from React app count. |

The separate App.tsx and four standalone hooks for feed, intelligence, coaching and audio also match the complete archive. The website branches main and aegis-unified-v2 shared c983f0c at the initial audit. The branch name alone does not demonstrate that the overlay was installed.

## First integration checks

1. The Hive App.tsx lines 90–96 call both feed hooks while selecting AO2022. useAegisFeed.ts lines 65 and 175–176 default to localhost:8765 and call connect on mount. Test a disconnected browser and capture WebSocket requests. Require replay isolation before public integration.
2. App.tsx lines 37–40 include derived scores with fallback values. Label constructed metrics explicitly and check every display against its source. Preserve the existing website evidence review.
3. Trace dashboard launch through the drawer, Phoenix iframe and AO panel. Capture bundle hashes, playback clocks, focus return, mobile overflow, lifecycle cleanup and audio behavior. Compare against the saved V2 preview using identical replay time points.

## Coverage boundary

The connector returned 147 readable path/commit observations grouped into 61 repository/path/content records. These are file observations, not counts of applications. The separate 45-file check covers one Hive revision. Candidate search used saved files, branch names and GitHub commit listings. Some commit responses stopped at 300 files. Direct Git transport required credentials unavailable in this workspace. Full Git history, alternate paths, inaccessible branches, local worktrees, deleted refs and the deployed bundle remain unverified. No dependency install, browser execution or runtime ranking was performed. Keep the migration decision open until those gaps are reconciled.
