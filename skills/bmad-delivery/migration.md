# Plan and recover a migration

Use the selected graph and existing native results under SKILL.md. For read-only
requests report the comparison and stop without saving or dispatching. Stay within
the original grants, audience and cumulative limits even when tracing dependencies.

## Determine impact

1. Compare accepted, proposed and actual state separately. Bind exact revisions,
   hashes and changed clauses to owners, decisions (including ADRs), native links
   and obligations. Verify both versions against Git history, complete diffs and
   actual use, including imports, generated clients, wire behavior, configuration,
   lockfiles and resolved dependencies. Match built and published outputs to
   trusted source, version and digest and to what each consumer actually runs.
   A newer release alone does not change a pin.
2. Walk upstream to producers and downstream to every direct and indirect consumer
   until no new paths remain. Check tests, documentation, published artifacts,
   supported deployments, open branches and pending work even without a code hit.
   For each path record evidence and reasons for inclusion or exclusion, affected
   owners, required changes and proof. Reconcile against **Discover related work**.
   Unknown consumers, conflicting sources, inaccessible evidence or missing
   authority block affected paths. Give the exact evidence or owner resolution
   needed. Hold the whole change if impact is uncertain. Never probe outside scope.
3. For each supported and proposed version pairing, including mixed stages and
   rollback, compare required outcomes with observed behavior and evidence gaps.
   Breaking means a promised combination fails or loses a guarantee. Compatible
   requires preserved guarantees, including defaults and error handling. An
   optional field can break a strict reader. For unchanged semantics with changed
   provenance reverify origin, bytes, resolution and affected handoffs. Distinguish
   unrelated edits by proven isolation and identical inputs by exact comparison.
   Record current exposure separately from upgrade risk. Never infer safety from
   a version label, text match or standalone pass.

## Decide and sequence

Preserve the accepted design. Apply **Resolve decisions** before adopting any
material change, including compatible contract changes. Bind explicit dated
approval by the responsible owners to the exact predecessor, proposed delta,
impact and exclusions, alternatives and trade-offs, chosen order, allowed
combinations and coexistence limits, exit proof, retirement and recovery or
rollback conditions. Recheck that decision before each step. On rejection or
material drift retain the last accepted position and hold for a matching decision.
Approval alone grants no operations.

Route amendments through **Resolve decisions** and **Admit a bounded successor**
for additions. Verify revised authoritative sources, obligations, allowed paths,
dependencies and stage checks. Require applicable hosted publication and readback
and current independent story, set and aggregate passes before affected builds.
Advance under **Choose one step** in approved dependency order. For example,
verify dual support with old clients, migrate and verify each consumer, then
consider withdrawal. Require proof for every still-supported pairing and all
exit conditions before retirement. A deadline alone cannot establish readiness.
On failure or expiry hold unsafe transitions and report the authorized recovery
path. Never silently roll back, deploy or publish.

## Reconcile each transition

On change, interruption and resume recover the decision chain and actual state
per target under **Record and recover each step**. Compare actual changed paths
and contents, including pending edits, to approved scope. Verify handoffs,
deployed versions, remaining old consumers, time bounds, receipts and failures.
Preserve partial effects and hold discrepancies. Never treat a plan as rollout.

Apply **Bind proof before reuse** immediately, even while held. Record the first
invalid gate, reasons and every dependent gate through interactions and aggregate
acceptance, including in-flight work. Retain independently verified unaffected
proof with its bindings. For example, an unchanged client can retain isolated
checks while provider interaction reopens. Even for identical behavior a new
candidate commit resets all its implementation gates through CI. Report remaining
obligations and resume only at the first missing authorized step.
