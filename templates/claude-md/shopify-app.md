# Project name (Shopify app)

One or two sentences: what the app does for merchants.

## Commands
- Dev (tunnel + app): `shopify app dev`
- Deploy app config and extensions: `shopify app deploy`
- Tests: `<command>`

## Shopify rules
- Admin API version is pinned in `shopify.app.toml` / config. Upgrade on purpose: read the changelog, run tests, then bump.
- Embedded admin uses session tokens from App Bridge; verify them on every backend request.
- Webhooks: verify the HMAC over the raw body, respond 200 fast, do the work in a queue, skip duplicates by webhook id.
- Mandatory privacy webhooks (customers/data_request, customers/redact, shop/redact) must keep working.
- Charges only through the Billing API. Plan limits are checked on the server.
- Storefront changes ship as theme app extensions (app blocks and embeds), never by editing a merchant's theme files.
- Admin GraphQL: request only needed fields, paginate with cursors, back off on throttling, always check `userErrors`.

## Rules
- Never log access tokens or customer personal data.
- Test on a development store first; never run destructive operations on a real store.
- Anything that changes a merchant's store or contacts customers needs a confirmation step in the UI.

## Before you finish
- Tests pass, and the change works on a development store.
- If scopes changed, the App Store listing and privacy details still match.
