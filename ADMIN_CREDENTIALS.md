# Admin Account Bootstrap

The admin bootstrap command reads credentials from environment variables and
does not contain a default password.

Set these variables in the hosting provider's secret environment-variable
settings before running `ensure_admin_user`:

```text
ADMIN_BOOTSTRAP_USERNAME=<admin-username>
ADMIN_BOOTSTRAP_PASSWORD=<unique-strong-password>
ADMIN_BOOTSTRAP_EMAIL=<admin-email>
```

On Render, `render.yaml` declares these variables as unsynchronized secrets.
Add their values in the Render dashboard. On Vercel, create the initial admin
after configuring the production database by running Django's
`createsuperuser` command against that database.

Do not store production credentials in this repository. Rotate any credentials
that were previously committed.

The custom dashboard is at `/dashboard/`. The Django admin path defaults to
`/control-room-admin/` and can be changed with `ADMIN_PANEL_PATH`.
