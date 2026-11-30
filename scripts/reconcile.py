"""Reconcile one named branch version through its feature service."""
import argparse
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlsplit
from uuid import uuid4


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("service", help="HTTPS FeatureServer root URL")
    parser.add_argument("version", help="Exact owner-qualified named version")
    parser.add_argument("--post", action="store_true", help="Post a conflict-free reconcile to Default")
    args = parser.parse_args()
    url = urlsplit(args.service)
    if (url.scheme != "https" or not url.hostname or url.username or url.password
            or url.query or url.fragment or not url.path.rstrip("/").endswith("/FeatureServer")):
        parser.error("Supply an HTTPS FeatureServer root URL without credentials or query parameters.")
    import arcpy
    service = args.service.rstrip("/")
    names = {v.name for v in arcpy.da.ListVersions(service)}
    defaults = [n for n in names if n.lower().endswith(".default")]
    if len(defaults) != 1 or args.version not in names or args.version in defaults:
        parser.error("Select one existing named version and verify Default is visible.")
    directory = Path("logs")
    directory.mkdir(exist_ok=True)
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    log = directory / f"{stamp}-{uuid4().hex}.txt"
    print(f"Version {args.version}; target {defaults[0]}; log {log.resolve()}")
    try:
        result = arcpy.management.ReconcileVersions(
            input_database=service, reconcile_mode="ALL_VERSIONS",
            target_version=defaults[0], edit_versions=[args.version],
            abort_if_conflicts="ABORT_CONFLICTS", conflict_definition="BY_OBJECT",
            with_post="POST" if args.post else "NO_POST", with_delete="KEEP_VERSION",
            proceed_if_conflicts_not_reviewed="NOT_PROCEED", out_log=str(log))
    except arcpy.ExecuteError:
        print(arcpy.GetMessages())
        return 1
    print(result.getMessages())
    return 1 if result.maxSeverity else 0


if __name__ == "__main__":
    raise SystemExit(main())
