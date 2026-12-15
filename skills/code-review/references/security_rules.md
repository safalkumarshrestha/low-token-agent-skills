# Security Escalation Checklist (Loaded Only on Risk Signals)
- **SQL / Query Safety:** Verify all dynamic queries use parameterized bindings, never string interpolation.
- **Secrets & Tokens:** Reject hardcoded credentials, API keys, or unmasked secrets in logs.
- **Auth & Permissions:** Confirm auth checks run before state mutations and verify least-privilege scopes.
- **Command / Code Execution:** Flag `eval`, `exec`, `shell=True`, or unsanitized user input in subprocess args.
