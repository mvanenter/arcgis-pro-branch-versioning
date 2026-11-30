# Build the editing map and train a reviewer

Use a disposable inspection point with AssetID PILOT-01 and a text field InspectionStatus initially set to Pending. Add the published service to a new Pro map. Name the map Asset inspections, label by AssetID, symbolise by InspectionStatus and expose both fields in the pop-up. Set the inspection layer as editable in Contents. Save the project.

In Task Designer, create a task item named Review an asset inspection. Add the following manual steps and copy each completion check into its instructions. Bind the inspection layer to the task in your own project. Export the task item after testing against the deployment.

| Step | Action in Pro | Completion check |
| --- | --- | --- |
| Choose a version | In Contents use List By Data Source. Open Versioning, create a named version from Default and switch to it. | Confirm the owner-qualified name on the data source before editing. |
| Update inspection | Select PILOT-01, open Attributes, update InspectionStatus and save edits. | Refresh the feature and read the saved status in that version. |
| Hand over | Record asset ID, version, intended status and inspection evidence. Close the editing view to release locks. | Reviewer can open the version. |
| Reconcile | Reviewer opens the named version and reconciles against Default using object-level conflicts. | Inspect the Conflicts view and compare original, current and target values. |
| Resolve and post | Choose the status supported by inspection evidence, mark reviewed, save and post. | Switch to Default, refresh and check PILOT-01. |

## Two-editor exercise

Create versions A and B from the same Pending baseline before either edit. In A set the status to Inspected. In B set it to Reinspection required. Save both. Post A first and verify Default now says Inspected. Reconcile B interactively. The reviewer should see competing edits to the same point. Compare the three representations and record why the inspection evidence supports the selected status. Post B, refresh Default and record the observed value.

To exercise the script, try it on B after A posts and before the interactive reconcile. Its abort-on-conflict setting leaves posting for human review. Review the geoprocessing messages. For a control run, edit a different asset in a fresh version and verify that reconcile alone leaves Default unchanged. Verify a subsequent explicit post reaches Default.

[Esri branch reconciliation and conflict review](https://pro.arcgis.com/en/pro-app/latest/help/data/geodatabases/overview/reconcile-and-post-edits-to-a-branch-version.htm)
