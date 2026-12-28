# Security

**Reporting a vulnerability.** Write to support@letsgrowmore.app with the subject "Security". Please do not open a public issue. Tell us what you
found, how to reproduce it and what you think it allows. We answer within three working days.

**In scope here:** the example code in this repository. **The hosted service** (`app.letsgrowmore.app`) is in scope for a report too; please test only
against the public demo address or a shop of your own, never against someone else's shop, and do not run load tests.

**Never commit a secret.** No example needs one in a file. A token goes in an environment variable; a service key file stays outside the repository.
If you published a key by mistake, revoke the connection in the app's settings at once: revocation takes effect on the next request.
