# Project name (Laravel)

One or two sentences: what this app does and who uses it.

## Commands
- Install: `composer install && npm ci`
- Run: `php artisan serve` and `npm run dev`
- Tests: `php artisan test` (or `vendor/bin/pest`)
- Format: `vendor/bin/pint`
- Queue worker (needed for jobs and webhooks): `php artisan queue:work`

## Conventions
- Controllers stay thin: validation in Form Requests, logic in actions or services, side effects in jobs.
- Every new endpoint gets a feature test in `tests/Feature`.
- Use Eloquent relationships and eager loading (`with()`); check for N+1 queries in new list endpoints.
- Config values come from `config/*.php`, never `env()` outside config files, because config is cached in production.

## Database
- Every schema change is a new migration; never edit a migration that has run in production.
- Big tables: add columns as nullable, backfill in a queued job in batches, then add constraints.
- Use `php artisan migrate --pretend` to read the SQL before running a risky migration.

## Rules
- Never commit `.env`; add new keys to `.env.example` with a safe placeholder.
- Anything slow (API calls, email, exports) goes in a queued job, not the request.
- Log with context (`Log::info('message', ['user_id' => ...])`), never log tokens or passwords.

## Before you finish
- `php artisan test` and `vendor/bin/pint --test` pass.
- New migrations run up and down cleanly on a fresh database.
