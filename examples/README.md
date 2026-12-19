# Examples and Evaluation Assets

## Territory capture demo

`territory-demo/` is a minimal Rojo project. Build it into a Roblox place file with:

```bash
rojo build examples/territory-demo/default.project.json --output territory-demo.rbxlx
```

The demo includes:
- A server-created capture point.
- A RemoteEvent where the client sends only a zone identifier.
- Server-side type/allowlist validation, server-derived character position, range checks and a per-player cooldown.
- A strict typed helper used by the demo.

The point counter is in-memory and resets when the server stops. This is a security-routing example, not a production save system. It does not contain a DataStore, purchase flow or live experience IDs.

## Before/after
See [remote-validation.md](before-after/remote-validation.md) for an intentionally unsafe request handler and its safer server-authoritative pattern.

## Agent evaluations
See [skill-routing.json](../tests/evals/skill-routing.json). These test prompts describe expected skill routing and safety properties. They are a regression benchmark, not a claim that a particular external agent has passed the prompts. Use them in the target agent runtime and record its actual transcript/result.
