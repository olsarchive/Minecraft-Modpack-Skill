# Combining packs, bilingual quests and catch-up installs

Read the relevant section only. Keep the main authorization, settings and old-save gates. Reuse one change list: source/version → local ID/provider → decision and reason → evidence. Reuse results only for identical inputs and assertions. Report deltas, first counterexample and missing checks.

## Coexistence

- Identify features by registry ID and event handler, not translated name. For two mounts sharing a key, test riding A, riding B and dismounted. Only the current mount should respond. Verify owner, passenger, inventory and entity uniqueness after a dimension round trip.
- Try the highest-risk interaction on a clone first. Separate additions compatible with existing terrain from generator replacements. A separate dimension is an option, not permission to duplicate or disable overworld spawns. Verify registration, new terrain, actual structures, natural spawns and old chunk boundaries separately. A summoned mob does not prove natural spawning.
- Test both sides of ecology integration: eligible tethered prey triggers eating and progress; untethered, oversized or protected entities stay safe. Progress without the action is not parity.

## Bilingual quests

1. Use the [quest identity checks](quest-flow.en.md). Per source, distinguish unchanged, adapted, local and deferred entries with reasons. Compare conditions, guidance and rewards independently. Counts alone do not establish coverage.
2. Keep stable IDs across locales. Compare title, body, hints, placeholders and line breaks by key. Start with a shared name from different providers. Can each reader identify the system, location, supplies, action and success signal? Keep applicable instructions; align changed steps with local mechanics.
3. Prefer original checks and rewards when providers and economy match. Distinguish intentional omissions from missing providers; avoid blanket XP. Record original, substitute and reason. Test incomplete, completed/unclaimed and claimed states for lost or duplicate rewards. Reloading definitions does not prove delivery.

## Friend upgrades

- Inspect recipient loader, enabled hashes, quest definitions and shared files. Use a delta for matching baselines or a direct upgrade from a verified older starting point. State the required base. Include redistributable dependencies; downloads are not offline. For unknown inputs request a minimal diff.
- **Counterexample:** a base-only player lacked the loader upgrade required by the newest quest patch. Chapter and English locale mismatches appeared next. Preflight all conflicts before writing; never relax hash checks one at a time.
- Classify whole-file differences. Merge only proven keys or IDs in shared locales and groups, preserving unrelated entries. Do not duplicate applied changes. Stop with locations for ambiguous ownership, duplicate keys, conflicting values or unknown quest identities. Restore the recipient's original bytes, not the host's.
- Test offline on independent fixtures: matching, skipped version, extra translation, conflict, repeat install and interrupted rollback. Verify target manifest, settings, saves and progress. Report archive integrity, offline install, real launch and multiplayer separately. Exclude accounts, worlds, logs and personal settings.
