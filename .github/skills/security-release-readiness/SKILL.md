---
name: security-release-readiness
description: >-
  Apply an evidence-based secure-development and release checklist to code
  changes, pull requests, CI workflows, and production releases across
  repositories. Use proactively for code changes, especially changes to
  identity, authorization, tenant isolation, resource allocation or quotas,
  administrative paths, dependencies, build pipelines, artifacts, and
  deployment. Scale the review to the change's risk and report evidence and
  gaps without claiming unverified controls are in place.
---

# Security Release Readiness

Apply the six-stage checklist below to the current change. Scale the depth to
the change's risk: briefly assess unaffected stages and mark them **N/A** with
a reason rather than skipping the assessment. Use the repository's own
architecture, policies, workflows, tests, and release procedures as evidence.

## Principles

- Treat security as a lifecycle from design through production, not just a code
  scan before release.
- Identify the repository, changed paths, affected services, trust boundaries,
  and deployment scope before assessing controls.
- Treat project-specific status statements as hypotheses until verified in the
  current repository and environment. Do not carry another project's control
  status or gaps forward as facts.
- Distinguish **Verified**, **Partial**, **Gap**, **Unverified**, and **N/A**.
  Cite concrete evidence such as a file and line, test, workflow/job, ruleset,
  artifact digest, or deployment record. Lack of access is **Unverified**, not
  **Verified**.
- A document, instruction, or skill does not enforce a control. Confirm
  enforcement in the applicable repository/org rules, CI, or deployment
  system. Do not claim compliance or certification based only on this
  checklist.
- Keep the change in scope. Report missing controls and recommend targeted
  follow-up rather than silently expanding implementation scope.

## Checklist

### 1. Design and threat model

- Identify affected assets, actors, entry points, trust boundaries, and
  security assumptions.
- For changes involving identity or access, consider authentication,
  authorization, tenant boundaries, credential revocation, and administrative
  access.
- For resource allocation, compute, or quotas, consider cross-tenant
  isolation, exhaustion, allocation races, and enforcement at the trusted
  boundary. Adapt these checks to the actual domain; GPU-specific checks may
  be N/A for unrelated systems.
- Update or reference the relevant threat model for meaningful changes. Show
  a concrete data-flow or abuse-case diagram when it helps explain the risk.

### 2. Independent PR review

- Identify sensitive code paths and workflow/configuration changes that need
  review by someone other than the author.
- Check whether ownership rules and required approvals cover those paths.
  Review evidence in CODEOWNERS, repository/org rulesets, or equivalent
  settings; do not infer enforcement from a past approved PR.
- Treat changes to CI, permissions, release, or deployment workflows as
  security-sensitive.

### 3. Security tests

- Check for tests covering the relevant negative and boundary cases, including
  where applicable:
  - one tenant cannot read or mutate another tenant's resources;
  - revoked or expired credentials stop working;
  - invalid authentication and unauthorized actions are denied;
  - requests at, below, and above quotas behave correctly;
  - concurrent allocation or authorization changes cannot bypass isolation.
- Include positive controls so denial tests also demonstrate that valid
  requests still work.
- Run the focused tests available in the repository. Report missing,
  failing, or unavailable tests explicitly; do not weaken or skip a failing
  security test to make the check pass.

### 4. Merge checks

- Verify secret scanning, code/security analysis, and dependency checks run
  for the relevant changes and are required merge checks where policy calls
  for them.
- Inspect GitHub Actions workflow references and pin third-party actions to
  full commit SHAs. A version tag in a comment may document the referenced
  release but is not a substitute for the SHA.
- Verify required checks and independent reviews in the actual repository or
  organization settings when accessible. Workflow definitions alone do not
  prove that checks are required to merge.

### 5. Software supply chain

- Trace the source revision and build process to the released artifact.
- Record and verify the immutable artifact digest; ensure the SBOM describes
  that artifact.
- Verify that build provenance is generated, signed by an accepted identity,
  and validated by the deployment path. Merely producing an unsigned
  attestation is not proof of signed provenance.
- Report any missing link between source, build, SBOM, provenance, and
  deployed digest.

### 6. Production release and rollback

- Verify independent approval applies to the exact artifact digest being
  deployed, not just a branch, tag, or general release.
- Confirm the approval record can be tied to the deployed digest.
- Confirm a known-good artifact digest is recorded and the rollback procedure
  can restore it; distinguish a documented procedure from an exercised
  rollback.
- Report unavailable deployment or approval evidence as **Unverified**.

## Readiness report

Summarize findings in a compact table:

| Stage | Status | Evidence | Gap or next action |
|---|---|---|---|
| Design and threat model | | | |
| Independent PR review | | | |
| Security tests | | | |
| Merge checks | | | |
| Software supply chain | | | |
| Production release and rollback | | | |

Then provide:

1. The highest-risk findings first, with affected path/line or control and a
   concrete impact.
2. Tests and checks actually run, with results; separate checks not run from
   checks that passed.
3. The smallest actionable next steps for each **Gap** or **Unverified**
   control.
4. Any enforcement dependency that requires a repository owner, organization
   administrator, CI maintainer, or deployment owner.

Do not report the release as ready if a critical applicable control is a
**Gap** or **Unverified**. State the blocker and the evidence needed to resolve
it.

## References

- [Internal secure-release control matrix](https://toagi.sharepoint.com/:p:/s/G42Americas-Engineering/cQrKXy4f-4c1R47hql-jYY-TEgUCI0snqihbweKUDwyAyMtkWA) — user-provided source link; may require company access. This skill was authored from the user's supplied table and screenshot because the link was inaccessible in the authoring environment.
- [NIST SP 800-218: Secure Software Development Framework (SSDF)](https://csrc.nist.gov/pubs/sp/800/218/final)
- [OWASP Application Security Verification Standard (ASVS)](https://owasp.org/www-project-application-security-verification-standard/)
- [SLSA v1.2 specification](https://slsa.dev/spec/v1.2/)
