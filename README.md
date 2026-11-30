# Enterprise geodatabase editing with ArcGIS Pro branch versioning

A migration and training example for teams moving shared editing workflows from ArcMap and traditional versions to ArcGIS Pro and a branch-versioned feature service. A field team and an asset reviewer use separate named versions to update one inspection point. The reviewer decides which inspection status reaches Default.

## Start here

1. Follow [the migration runbook](docs/migration.md) to prepare the pilot data and publish the service.
2. Use [the editing exercise](docs/editing.md) to build a simple Pro map and Task, practise a conflict and verify the posted value.
3. Use [the ArcPy script](scripts/reconcile.py) for a single named version. Reconcile is the default operation. Adding --post requests a post after a successful reconcile. Both paths change server-side state. Use a signed-in ArcGIS Pro Python environment with the necessary Enterprise permissions.
4. Record adoption and operational results using [the evaluation plan](docs/outcomes.md).

Example from the ArcGIS Pro Python Command Prompt after replacing the example URL and version name:

~~~bat
python scripts/reconcile.py https://gis.example.org/server/rest/services/InspectionPilot/FeatureServer editor.InspectionA
~~~

A reviewer can repeat the command with --post for an approved version. Read the Esri messages and verify Default in Pro after posting. Logs stay local in logs/. Release editing sessions before running. A service with Version Management enabled is required. ArcGIS Enterprise 11.2 and later requires the ArcGIS Advanced Editing user type extension for this tool.

This repository contains a Task authoring recipe and map specification. The service and its permissions belong to the deployment. The exercise can be read offline. Live editing and conflict testing require ArcGIS Enterprise.

[Esri Reconcile Versions tool reference](https://pro.arcgis.com/en/pro-app/latest/tool-reference/data-management/reconcile-versions.htm)
