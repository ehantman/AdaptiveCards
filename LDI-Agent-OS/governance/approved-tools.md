# LDI Agent OS — Approved Tools Allowlist

**Owner:** Raine
**Last reviewed:** 2026-05-07

Tools are tiered by the maximum sensitivity of data they may touch. An
agent operating at sensitivity tier N may only invoke tools with tier <= N.
Tier 3 tools require Raine approval per use case.

If a tool is not on this list, it is not approved. Adding a tool requires
a written justification, a Raine sign-off, and a corresponding update to
`.claude/settings.json` and any relevant department `governance.config`.

## Tier 1 -- public / low-risk

| Tool / connector | Capability                                | Notes                              |
| ---------------- | ----------------------------------------- | ---------------------------------- |
| Filesystem (read/write within `~/LDI-Agent-OS/`) | Local file ops             | Restricted to build root           |
| Bitly MCP        | URL shortening, QR codes                  | Public-content only                |
| `xlsx` skill     | Spreadsheet generation                    | Skill bundled at Tier 3            |
| `docx` skill     | Document generation                       | Skill bundled at Tier 3            |
| `pdf` skill      | PDF generation / parsing                  | Skill bundled at Tier 3            |
| Public web (read-only) | Reference research                  | DENIED by default; Raine-approved per task only |

## Tier 2 -- internal

| Tool / connector | Capability                                | Notes                              |
| ---------------- | ----------------------------------------- | ---------------------------------- |
| MS365 (Mail, Files, Calendar) | Tenant-scoped read/write     | Discovery scan: pattern only       |
| Google Drive (LDI workspace) | Doc collaboration              | Internal docs only                 |
| HubSpot          | CRM read/write                            | Internal pipeline data             |
| SalesChain       | Pricing, deal history, configurator       | Internal commercial data           |
| e-automate       | Inventory, billing, service               | Internal operational data          |
| Power BI         | Dashboard publish/embed                   | Internal reporting                 |
| ConnectWise      | Service ticket data                       | Internal operational data          |
| CEO Juice        | Performance reports                       | Internal benchmarking              |
| Zapier MCP       | Internal workflow orchestration           | No external destinations           |
| Gmail (LDI)      | Mail send/receive within tenant           | No external personal accounts      |
| Calendar (LDI)   | Internal scheduling                       | Tenant-scoped                      |

## Tier 3 -- client / regulated

| Tool / connector | Capability                                | Approval                                 |
| ---------------- | ----------------------------------------- | ---------------------------------------- |
| Enterprise account folders (Atlantic Health, NYU Langone, Northwell) | Read scoped client artifacts | Per-engagement Raine + Robert sign-off |
| Executed contracts vault | Read-only contract reference        | Per-task Raine approval                  |
| Service-field PHI-adjacent records | Field service notes that may include patient context | Per-task Raine approval; Tier 3 redaction skill must run on every output |

## Connector configuration

Connector secrets live in the Cowork tenant secret store, never in this
repo. The `.claude/settings.json` allowlist names connectors by MCP prefix
only (e.g. `mcp__ms365__*`). Adding a real binding is a Dan task during
Cowork attach.

## Egress posture

Network egress is denied by default. The `deny` block in
`.claude/settings.json` blocks `curl`, `wget`, `nc`, `ssh`, `WebFetch`,
`WebSearch`. Any agent that needs egress must request a per-task waiver
from Raine, which is logged.

## Review cadence

Raine reviews this allowlist quarterly. Material additions (new vendor,
new connector class) trigger an off-cycle review.
