# Stage Control

Current stage: `kila`

Only global skills and the current Frame's stage skills are active in Codex and Claude.

## Frame Status

| Frame | Installed version | State |
|---|---|---|
| MiliFrame | `3.4.1` | `frozen` |
| MicreFrame | `-` | `not-installed` |
| UnaFrame | `0.1.5` | `frozen` |
| KilaFrame | `0.1.6` | `active` |

## Active Skill Policy

### Global

- `check-repo-health`
- `init-research-project`
- `manage-data-versioning`
- `manage-frame-registry`
- `manage-git-workflow`
- `manage-stage-control`

### KilaFrame stage

- `build-procedure`
- `build-response-draft`
- `build-revision-plan`
- `convert-origin-docx`
- `convert-response-docx`
- `edit-markup-docx`
- `execute-procedure`
- `init-revision-workspace`
- `kila-record-human-decision`
- `make-clean-docx`

## Transition History

| Time | From | To | Reason | Gate |
|---|---|---|---|---|
| 2026-12-20T03:50:28Z | none | mili | MiliFrame project initialized | initialization |
| 2026-12-20T04:23:00Z | mili | una | Approved frozen handoff to Una for RESS manuscript revision in Kila | audit-content-compliance:pass |
| 2026-12-20T04:24:47Z | una | kila | Enter Kila for RESS manuscript revision | human-confirmed |

<!-- miliframe-stage-control-data
{
  "current_stage": "kila",
  "frozen_frames": [
    "mili",
    "una"
  ],
  "history": [
    {
      "at": "2026-12-20T03:50:28Z",
      "from": "none",
      "gate": "initialization",
      "reason": "MiliFrame project initialized",
      "to": "mili"
    },
    {
      "at": "2026-12-20T04:23:00Z",
      "from": "mili",
      "gate": "audit-content-compliance:pass",
      "handoff_sha256": "9e768244fc39742663d885199ceda640be6b348b0ed7f1d86a415dc53eb4fa08",
      "reason": "Approved frozen handoff to Una for RESS manuscript revision in Kila",
      "to": "una"
    },
    {
      "at": "2026-12-20T04:24:47Z",
      "from": "una",
      "gate": "human-confirmed",
      "reason": "Enter Kila for RESS manuscript revision",
      "to": "kila"
    }
  ],
  "schema_version": 1,
  "updated_at": "2026-12-20T04:24:47Z"
}
miliframe-stage-control-data -->
