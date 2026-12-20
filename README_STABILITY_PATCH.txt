OB56 stability patch (conservative)
==================================

Source: TEST3.zip (OB56). OB55 was used only as a timing/configuration reference.

Changes made
------------
1. Restored OB55 baseline timing values in br_engine.py: MATCH_IDLE_TIMEOUT 10 -> 22 seconds; MATCH_SEARCH_TIMEOUT 30 -> 45 seconds.
2. Restored OB55 TEAM_PEER_WAIT_TIMEOUT in main.py: 5 -> 10 seconds.
3. Bounded the custom DNS fallback to a 5-second total budget (1-second per attempt).
4. Removed the resolver's hardcoded fallback IP for arbitrary hostnames; unresolved hostnames remain hostnames so the normal resolver reports failure.
5. Changed main.py's play_matches collection to retain only active tasks and consume task exceptions on completion.
6. Tracked br_engine.py match-completion callback tasks until completion and consumed exceptions.
7. Restored requirements.txt, .python-version and Procfile from OB55 as a starting point for deployment metadata.

Security and runtime data
-------------------------
All JSON runtime data, account credentials, token caches, device fingerprints, .env files, and __pycache__ files were excluded from this ZIP. The application may create fresh JSON files on first run; restore only your own private data locally if required. Never publish account/password/token files.

Verification performed
----------------------
- AST syntax parsing for every included Python source file.
- Offline mocked task-lifecycle test: 150 task cycles; verifies no retained task references and no task exceptions.
- No live game/network requests were made.

Limitations
-----------
This is a conservative source patch, not proof of 100+ real match stability. The offline test validates task-reference cleanup logic only. DNS, remote resets, server behavior, hosting limits, and match throughput require testing in your own authorized staging environment. Review requirements.txt against imports on the actual host before deployment.

Run offline test
----------------
python offline_stability_test.py

Run syntax check
----------------
python -m compileall -q .
