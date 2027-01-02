# 0002. Domain boundaries and ownership

Status: Accepted

Products combine capabilities across business domains. Organize clients by
product and implementations by bounded context. Each context owns its data.
Keep Bazel targets private and grant explicit access to published contracts.

| Source | Forbidden transitive dependencies |
|---|---|
| Context | Other contexts, apps |
| Product app | Other products, domains |
| Platform | Domains, apps |
| Technical libraries | Domains, apps, platform, contracts |
| Contracts | Domains, apps, platform, libs |

CI checks the Bazel graph, directory names, workload registration and explicit
CODEOWNERS entries. Reviewers check native imports, effective review permissions
and database isolation separately. Keep shared business logic inside its owner.
