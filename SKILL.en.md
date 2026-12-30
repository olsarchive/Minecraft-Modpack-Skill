---
name: minecraft-modpack-upstream-sync
description: Use when syncing a customized Minecraft pack with upstream, combining packs, porting bilingual FTB quests or preparing offline friend upgrades while preserving worlds, progress and local patches across Fabric or NeoForge.
---

# Sync a customized modpack with upstream

For multiple packs, bilingual quests or catch-up installers, read only the matching [integration case](references/pack-integration.en.md). Verify gameplay, not versions, file counts or startup alone.

This is an AI operating guide with read-only tools, not an automatic updater. Prefer native mods for the target loader. Aim for equivalent gameplay rather than forcing every reference file into the instance. Rewriting entire mods is outside the default scope. Consider a small adaptation only when its root cause, limited scope, reproducibility, and validation are clear; otherwise preserve local gameplay and record deferred features.

## Decision and verification

Confirm the plan and scope. Use [maintenance decisions](references/maintenance.md) for patch retirement, benefits and retest triggers. Read [settings protection](references/settings-check.md) and run [settings_guard.py](scripts/settings_guard.py) before and after launches or reloads, including failures and clean exit. Unexpected changes block handoff.

For spawn, model, interaction, recipe or friend-patch failures, first consult `references/runtime-repair-lessons.md` if installed locally.

Comparison schema v2 includes scripts. Review case, rename, identity and ambiguous groups before considering any file action. Inspect paths and content_status separately. Top-level Fabric, Forge and NeoForge IDs and hashes are hints, not proof of equivalent gameplay, nested providers or API compatibility.

## Establish the current scope

Carry forward the user's existing scope and authorization. If instructed to inspect now and test later, read the instance and prepare manifests and adaptation materials in a separate workspace. Do not copy a world while it is being saved, launch the game, modify MAIN, or edit the launcher database. If adaptations remain unresolved, explicitly say that testing is not the only remaining work.

Installation, desktop control, world entry, and publishing each follow the user's actual authorization. Later explicit permission can supersede earlier restrictions; do not ask again for permission already granted. If conversation history is incomplete, recover status from current files, manifests, and logs. Do not repeat or overwrite applied work because an old summary stopped at an earlier batch.

## Execution efficiency: finish work without adding gates

- Read the current ledger and batch diff; load only relevant references. Finish feasible offline work before focused playtesting. One runtime-dependent item does not block unrelated offline work.
- Within existing repair/application authorization, complete small, understood, backed-up fixes without separate approval rounds for diagnosis, preparation, and a one-field write. Ask only about unresolved scope, unique progress ownership, or unclear irreversible risk.
- Reuse unchanged evidence. Avoid repeated disk-wide scans, full log dumps, instance copies, and restarts per file. Filter and summarize first; store detailed evidence in files.
- Continue feasible native candidates, data mappings, and narrow patches. Block on concrete provider/API barriers. Replacing machines with ordinary blocks or changing the economy is not equivalent when original gameplay is required.
- Use observed failures as regression scenarios. Small documentation changes do not automatically need repeated agent reviews or a new test framework. Distinguish tool tests, textual self-review, and game tests.
- For farming quest icons, client compatibility, friend patches, or cleanup, consult [recent repair lessons](references/farming-lessons.en.md) only when relevant.

## 1. Identify the real baseline

- Confirm the launcher display name, actual directory, latest launch log's gameDir, and exact Minecraft and loader versions. Directory names and old records may be stale.
- Read previous migration records, backup manifests, final handoffs, and subsequent user feedback. Separate verified repairs, failed attempts, and withdrawn patches. An earlier claim of being fixed is not runtime evidence.
- Establish author baseline B, updated upstream U, and customized local L. Record multiple ancestors for mixed packs, such as a NeoForge base plus later Fabric content; do not invent a complete common ancestor.
- Read upstream removals, migrations, renames, and coupled dependency changes. Updating every mod is not a substitute for matching the author's release.

## 2. Produce comparison evidence

Use the [read-only comparison tool](scripts/compare_pack.py), starting with `--help`. It accepts original Modrinth ZIPs and actual instance directories, recording hashes, ZIP member differences, and three-way states. Extracted import-package directories, ordinary instance ZIPs, and empty inputs are unsupported and fail; do not interpret them as upstream deleting everything. Python 3.11+, standard library only; no downloads or installation.

```text
python scripts/compare_pack.py --base author-old.zip --upstream author-new.zip --local current-instance --out audit/three-way.json
```

This is a **path comparison with identity hints**, not an installation manifest. JAR renames, Fabric/NeoForge replacements, and remote index references cannot be classified as missing mods merely because a file is absent. World files are outside the tool's scope and need a separate read-only audit.

Write to a new output file outside every input. Use another report filename on reruns. Index client/server `env` conditions are preserved; optional or disabled conditions remain `unresolved` until the intended side is established. Side-specific overrides are unsupported; do not treat server-only files as client installation candidates.

| Difference | Decision |
|---|---|
| L equals U | Keep; ZIP compression-only changes need no update |
| U equals B, L differs | Preserve local changes, including local deletions |
| L equals B, U differs | Update candidate, still requiring dependency and gameplay validation |
| Both changed / unknown baseline | Conflict; inspect actual fields or archive entries |
| Upstream deletion | Investigate relocated functionality and old-world references; neither delete automatically nor mechanically keep obsolete high-priority overrides |

Complete the evidence manually: active and disabled JARs, mod IDs/versions/dependencies, declared nested JARs, configuration, KubeJS, resource/shader order, global-pack entry points, the actual world's enabled datapack order in `level.dat`, and world-local patches. Read copies or stable on-disk state and record the observation time.

## 3. Resolve complete feature chains

Follow [compatibility and historical failures](references/compatibility.en.md):

- Match Minecraft, mod ID, loader, version range, and hash. Identical names and versions can hide author modifications. Distinguish top-level duplicates from loader-selected nested dependencies.
- Look for a native build matching the author's target first; assess an existing bridge only if none exists. Connector recognizing a JAR does not prove its mixins, registrations, or events work.
- Read the **conditions** of past failures. Revalidate when target, dependency, data, or patch conditions have changed for an explainable reason. Neither permanently blacklist a changed version nor ignore a still-applicable failure.
- Preserve local gameplay and repairs. Do not downgrade the base, remove features, clear world data, or edit metadata to pretend compatibility merely to satisfy copied dependencies.
- Merge quests by chapter/task/condition/reward IDs and references. Combine local technology chapters with upstream additions; check chapter groups, dependency edges, items, and commands. ID count is not task count; report duplicate IDs as conflicts.
- Migrate datapacks and resource packs together, checking the effective provider of each resource. Treat recipe/registration IDs as KubeJS merge boundaries. Node syntax validation cannot replace Rhino and game-registry validation.

Read specialized guides as needed:

- Old FTB flow improvements, renumbering, condition/reward deletion, and missed DLC providers: [quest synchronization](references/quest-flow.en.md). Preserving progress does not mean retaining obsolete upstream logic.
- Cobblemon `species_additions` overwrites, coins/skins, model-query differences, Rhino, and build-tool repairs: [runtime and repair](references/runtime-and-repair.en.md). Collect separate evidence for disk content, resource-stack winner, final parsed objects, and behavior.

Quest drafts can use `parse`, `merge(B, U, L, notes)`, and `dump` from the [SNBT merge module](scripts/merge_quests.py). It is a Python module with no file writes or installation command. The caller writes to a separate new directory, preserves `notes`, and checks parsed round trips. Use the module's `MISSING` for absent files; produce no file when it returns that value. Duplicate keys are rejected by default. Only after proving the actual FTB parser uses last-value-wins may the caller explicitly supply a duplicate-record list and `last_wins=True`; do not relax all sources globally.

The module conservatively preserves local IDs, deletion intent, and conflicting fields. It **does not validate dependency graphs, item registration, commands, or functional equivalence**. Compare invalid references before and after merging; filenames are not quest dependencies. Changed chapter IDs, simultaneous additions sharing an ID, and upstream object deletions require review. A parseable draft is not ready to install.

When settings must remain unchanged, snapshot and compare every existing keybind, enabled resource-pack list and order, shaders, and configuration. Refresh snapshots after game exit so freshly saved settings are not overwritten. Resolve conflicting new default bindings by changing only the new bindings. Do not reset options or enable every upstream resource pack to accomplish synchronization.

## 4. Produce a reproducible adaptation manifest

### Completion gate for maximum feasible synchronization

When the user requests maximum feasible pack synchronization, installing the first native-mod batch is only a milestone. Maintain coverage of the reference pack's indexed, embedded and nested mods, configurations, quests, recipes/loot/shops, scripts, custom registrations, datapacks and resources. For each functional item record its source, actual local provider, differences, decision and evidence. Deduplicate equivalent features, but do not use a few easy mods as the denominator.

Distinguish equivalent retained content, adapted/applied content, candidates awaiting implementation or validation, explicit blockers, and uninvestigated items. Uninvestigated does not mean blocked. A chapter referencing a custom core does not make every quest a code-porting task. Check native target-version releases, existing local equivalents, configuration/data mappings, and small script or code adaptations before concluding that a substantial port is needed. Name the exact missing provider/version/interface and the alternative paths checked; no native release alone does not prove no feasible solution.

Continue batching authorized, feasible low-cost candidates. Claim maximum feasible synchronization only after coverage is complete, feasible items are completed or explicitly deferred by the user, and every remaining item has a concrete blocker and stated validation limits. A playable milestone may ship early, but retain the whole-pack backlog and do not end the task as if that milestone completed it. Restrictions on runtime testing do not prevent independent offline preparation.

For each item record its feature chain, B/U/L provenance and hashes, target source/download and hash, operation and reason, dependencies, retained local intent, conflict resolution, historical failure conditions, validation state, and rollback scope. Keep `candidate`, `blocked`, `static_checked`, and `runtime_passed` distinct.

Classify chains as lower-risk data adaptations, ongoing compatibility risks, or deferred because of missing providers or major rewrites. Risk class is not a pass result. Once dependencies close, test a batch together rather than asking the user to enter a world for each file. If dialogue/trainer bridges are missing, isolate the dependent DLCs too; removing the bridge cannot leave a claim that the DLC is usable.

Record custom patches' input hashes, source/diff, build command, output hash, associated failure, and retirement conditions. Mark undocumented old patches for investigation, not reproducible. Rebuild each new attempt from that chain's clean baseline instead of stacking patches on failed output.

## 5. Test and apply within authorization

For cross-version APIs, resource activation, random rewards, friend exports and TEST cleanup, read [6.0.1 completion lessons](references/601-lessons.en.md) when relevant. Continue the authorized task through all feasible offline chains, then concentrate runtime checks. Unresolved scanner warnings are not hard blockers; accepted sampling does not require endless exhaustive testing.

Bind the user's designated MAIN display name, stable launcher ID, and absolute path using launcher records and actual gameDir. Folder names alone do not establish roles: the display name and directory may differ completely. Pin that binding. Test/export copies must not silently become MAIN. Apply accepted content back to that original instance using an exact manifest, and export only from the synchronized, verified MAIN. If the user continued normal play in a copy, establish ownership of the latest progress and preserve linked save data before cleanup; never blindly promote a world containing test items.

Retain backups by default. Only perform the following cleanup when explicitly authorized for the listed targets. Removing rollback assets needs separate approval and an independent recovery path. Delete completed agent-verifiable test copies after confirming their accepted content is in MAIN and they contain no unique progress. Retain copies with specific outstanding manual checks. Record explicit user playtesting acceptance, including acceptance of residual scope for later repairs, without demanding exhaustive testing or inventing passes. Once required testing is complete or remaining scope is explicitly accepted, verify MAIN against the final manifest and remove obsolete TEST copies, duplicate staging, and failed exports. Resolve exact deletion paths, check open processes and unique data, retain necessary rollback material and compact evidence, verify reclaimed bytes, and remove corresponding stale launcher entries.

For mod-combination or world-behavior changes, confirm normal exit and create or reuse a scoped TEST copy. An understood, authorized quest-icon field repair may be backed up and applied directly without copying an entire world for one line. Reuse valid baseline evidence; otherwise verify the unchanged baseline before dependency-complete chains and the combined candidate. Use the real old world and corresponding player identity; a new offline account cannot prove the original party, PC, quests, and inventory survived.

Reuse and cite existing evidence when exact inputs, relevant configuration, and trigger conditions are unchanged. Retest affected scope when a chain or final combination changes; do not restart full-pack testing every time.

Use [batched acceptance and release](references/acceptance.en.md) for exhaustive static checks plus representative runtime tests. Do not default to testing thousands of skins individually; sample providers, interactions, and persistence mechanisms. Document a user's choice to skip world checks; menu success is not old-world success.

Within this batch's impact, check old Pok茅mon/forms/items, PC, battles, gym mode, quest rewards, currency, recipes, riding, old buildings/machines, resources, and shaders; save, exit, and reopen. This is not a full-pack exhaustive checklist every time. Stop the affected chain on unplanned region deletion, missing registrations, or reset data. Normal saving changes files: compare data semantics rather than demanding byte-identical worlds.

Apply to MAIN only within clear authorization, using the tested exact files and order. Back up replaced files; data migrations also need associated world/player/map backups. Recheck MAIN baseline hashes before applying and reassess drift. Never overwrite MAIN's world with TEST's world.

Patches for friends need target and original hashes, exact retired-file paths, and rollback instructions. Preflight different baselines; extraction over an existing instance can leave obsolete JARs active. Do not publish personal worlds, player/account data, launch tokens, or debug caches.

Report inspected, prepared, TEST-tested, MAIN-applied, and MAIN-verified scope separately. Applied content may be called installed for that batch. Distinguish TEST world success from MAIN menu-only success. Partial success cannot become all upstream content complete, every skin working, or full old-world stability. The skill cannot replace real execution, grant permission, or guarantee zero failures.
