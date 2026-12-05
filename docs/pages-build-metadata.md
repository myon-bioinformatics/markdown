# Pages build metadata

`real_world_pages_report.py` reads the canonical
`gh_identity.repository_metadata()` v2 record and a separate
`gh_identity.git_status()` observation. The adopted GHI source and digest
are recorded in vendor.lock.json. No tracked-byte scan or public URL probe
is needed for this report.

The flat page fields are `version`, `sha`, `shortSha`, `ref`,
`committedAt`, `subject`, `commitUrl` and `dirty`. The short SHA is
derived for display. A detached checkout has `ref: null`; Actions
environment variables do not replace the observed branch or HEAD SHA.
Commit URL requires `GITHUB_REPOSITORY` and uses `GITHUB_SERVER_URL`
or https://github.com. If identity cannot be measured, identity fields
are null with a stderr diagnostic.

Dirty status is independent: a complete observation yields true/false;
failed or truncated status yields null and the page displays
`(dirty unknown)`. Tests use real temporary Git checkouts and deliberately
misleading Actions refs to prove these boundaries. There is no legacy
metadata adapter or extra Git parser in the report.
