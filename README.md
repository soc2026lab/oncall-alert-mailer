# On-call Alert Mailer

Small IT infrastructure service that turns monitoring webhooks into on-call
emails. The monitoring platform posts each alert to `/alert`, and the service
sends it to the on-call rota through the SMTP relay at `smtp-relay.sandschina.com`.

SMTP host, port and the service account are set in `settings.py`. Run it on the
infrastructure tools host behind the internal load balancer:

    pip install flask
    flask --app app run --host 0.0.0.0 --port 8080

When the relay password is rotated, update `settings.py` and restart the service.
Last reviewed: 2026-12-18
