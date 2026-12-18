# Operation ARCHITECT-WEB v1.0

Read-only audit of the investor site and the website demo, including Matthew's “React dashboard revision”. The physical engineering campaign stays separate. Preserve the public narrative, standalone deck, drawer, existing AO replay and all React candidates. No source promotion or deployment is implied.

## Version ledger

| Candidate | Commit | index.html Git blob | Bytes |
|---|---|---|---:|
| matchpoint-website main and aegis-unified-v2 | c983f0cd559c50f7a4f5c3a496619db1792c55c6 | a3f659d304a9f942afb4240b5ff70356f6a084a6 | 585546 |
| MatchPoint-OS engineering/architect-v1.8-foundation, apps/matchpoint-website | 11945c0e8a2cd85e5ba52cce3642788670955eb8 | 5a59a8f3d2e60640f212e9259416898aa91ade1e | 624958 |

Both pages contain the same 23 section IDs in order, including navigation and dashboard shells. Neither has duplicate static IDs. From standalone to OS, Git reports 941 inserted lines and 105 deleted. Preserve both. Use standalone main as comparison base. The deployed commit remains unresolved. The indexed https://matchpointsystems.org/ page has a matching title and scoreboard text. A crawl cannot identify the deployed revision or visible runtime state. Obtain the hosting deploy record, build settings and response asset hashes before designating a release source.

## Findings and release checks

1. **Demo provenance**. Standalone index.html:5019 has a hidden SSE offline badge and :5052 defaults to SYSTEM LIVE. At :9318–9322 refreshReactionTime generates numbers and writes dashboard text. Audit every invocation and data source. Default to a clearly labeled demo or replay. Require trusted source identity, freshness and connection state before displaying live measurements. Disconnect must clear live status. Keep synthetic, replay and hardware metrics separate.
2. **Investor language**. Review :5973, :6049–6067, :6157 and :6704 against engineering evidence. Present sub-5 mm and glass-to-call latency as targets pending independent physical verification. Keep SSE timing separate. Preserve the $50,000 SAFE narrative and distinguish future milestones (:6847–6866) from achieved results. Verify certification, market, pilot and rule statements before publication. Distinguish the localized Genesis demo from the proposed ten-camera Phoenix system.
3. **Integration**. Standalone :2073 declares localhost port 5000 while the OS variant declares 8000. Confirm active routing, proxy and remote-user behavior. No viewer should need a local service for demo playback. Both HTML files have nine loopback references. Inspect actual requests before classifying reachability.
4. **Navigation**. Both files have unresolved static fragments #widgets, #analytics and #persona (standalone :5225–5227). Test JS routing and back navigation before changing IDs. Check the fixed 1400px drawer at :5299 on phones and keyboard-only navigation.
5. **Deployment**. Verify the production publish directory and exclude tools, raw reports and internal documentation from public builds. Keep audit outputs local. The tool executes no page scripts and uploads nothing.

## React dashboard revision — website demo acceptance

The investor page is the entry point. Preserve the on-demand slide-out and return visitors to their prior pitch section when it closes. Standalone has a Phoenix iframe with empty initial src (:5278), an AEGIS section (:5297) and assets/js/ao2022_match_panel.js (:12714). Its root package lists Vite only. The similarly named branch shares main's commit. These facts do not establish which React revision runs.

Compare the AEGIS React/Vite source, prior AEGIS Unified V2 package, bridge, OS apps/aegis-command-center/index.html (blob 663fc3bec683102d3a4792445a40002e527649f0), and existing embedded panel. Trace dashboard click to actual mount, iframe source or drawer, loaded bundle and feed. Record source and build hashes before selecting a candidate. React source lineage remains open.

Test desktop and phone launch, close, reopen, focus restoration, Escape, resizing and offline startup. Verify AO 2022 play, pause, scrub, restart and synchronized scoreboard, court, tactical wheel and audio from one playback clock. Check repeated opens for duplicate listeners, timers and streams. Capture console/network failures, screenshots and frame timings. These browser checks remain pending.

## Reproduce

Use Python 3.9+ and raw Git bytes. Run from this branch in a POSIX shell with OS pointing to the local MatchPoint-OS checkout.

    git show c983f0cd559c50f7a4f5c3a496619db1792c55c6:index.html > /tmp/mp-web.html
    git -C "$OS" show 11945c0e8a2cd85e5ba52cce3642788670955eb8:apps/matchpoint-website/index.html > /tmp/mp-os.html
    python3 tools/architect-web/audit.py /tmp/mp-web.html --os /tmp/mp-os.html > /tmp/mp-audit.json

Optionally append --public PATH with a saved public HTML response. A byte match identifies the HTML only. Transforms can change bytes. Exit 1 indicates source drift. Static flags are review leads, not verdicts. Initial tests matched both originals, recognized a simulated byte match, and rejected the OS page substituted for standalone. No physical engineering code, production pages or deployment settings were changed.
