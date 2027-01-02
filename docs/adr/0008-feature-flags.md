# 0008. Feature flags

Status: Accepted

## Decision

- Services evaluate flags through the OpenFeature SDK of their language, backed by flagd.
- Definitions live in `flags.flagd.json` inside the owning context, platform
  capability or app. Keys are unique across the repository.
- Every flag has an owner and an expiry date. CI rejects expired flags.
- New flags default to off. Code must also behave safely when flag evaluation fails.
- Flags do not replace expand/contract for database schema or API changes.

## Consequences

- Turning a flag on or off is a reviewed change.
- An expired flag blocks every pull request until it is removed or extended.
- No service runs yet; SDK integration and flagd deployment come with the first one.

## Defining a flag

Use the [flagd format](https://flagd.dev/reference/flag-definitions/):

```json
{
  "flags": {
    "ordering-cancel": {
      "state": "ENABLED",
      "variants": {"on": true, "off": false},
      "defaultVariant": "off",
      "metadata": {"owner": "brian-huanggg", "expires": "2027-06-30"}
    }
  }
}
```

Use `chore` or `refactor` for hidden work and `feat` for the pull request that
turns it on. Test both states.
