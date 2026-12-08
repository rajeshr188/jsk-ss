from django.db import migrations


REQUIRE_CANCELLATION_EVIDENCE = """
CREATE FUNCTION schemes_require_legacy_cancellation() RETURNS trigger
LANGUAGE plpgsql AS $$
BEGIN
    IF NEW.status = 'CANCELLED' AND NEW.configuration_snapshot_id IS NULL
        AND NOT EXISTS (
            SELECT 1
            FROM schemes_schemeclosurerequest AS request
            JOIN schemes_schemeclosureevent AS event ON event.request_id = request.id
            WHERE request.scheme_account_id = NEW.id
              AND request.status = 'CANCELLED'
              AND event.resulting_status = 'CANCELLED'
              AND event.sequence = 1
              AND (
                (request.source = 'OWNER_UNUSED' AND event.action = 'CANCEL')
                OR (request.source = 'OWNER_NO_MONEY' AND event.action = 'CLOSE_UNPAID')
              )
        )
    THEN
        RAISE EXCEPTION 'Legacy cancellation requires retained owner closure evidence'
            USING ERRCODE = '23514';
    END IF;
    RETURN NEW;
END;
$$;
CREATE TRIGGER schemes_legacy_cancellation_guard
BEFORE INSERT OR UPDATE OF status, configuration_snapshot_id ON schemes_schemeaccount
FOR EACH ROW EXECUTE FUNCTION schemes_require_legacy_cancellation();
"""


def protect_legacy_closures(apps, schema_editor):
    account = apps.get_model("schemes", "SchemeAccount")
    if account.objects.using(schema_editor.connection.alias).filter(
        status="CANCELLED", configuration_snapshot__isnull=True,
    ).exists():
        raise RuntimeError("Retain the schema for recorded legacy cancellations.")


class Migration(migrations.Migration):
    dependencies = [("schemes", "0061_unpaid_closure_event")]
    operations = [
        migrations.RunSQL(
            REQUIRE_CANCELLATION_EVIDENCE,
            "DROP TRIGGER schemes_legacy_cancellation_guard ON schemes_schemeaccount; "
            "DROP FUNCTION schemes_require_legacy_cancellation();",
        ),
        migrations.RemoveConstraint("schemeaccount", "cancelled_account_configured"),
        migrations.RunPython(migrations.RunPython.noop, protect_legacy_closures),
    ]
