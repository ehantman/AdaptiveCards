# LDI Agent OS — Windows Installer (MSI)

Test-install build of the LDI Agent OS scaffold for Windows. **This MSI ships the Tier 3 partial scaffold only** — Tier 0 (Build Engine), Tier 1 (router), Tier 2 (BA migration), and Phase 2.5 governance docs are not yet included.

| | |
|---|---|
| **Version** | 0.1.0 |
| **Filename** | `build/LDI-Agent-OS-0.1.0.msi` |
| **Default install path** | `%LOCALAPPDATA%\LDI-Agent-OS\` |
| **Install scope** | Per-user (no admin / UAC required) |
| **Code signed?** | **No.** SmartScreen will warn. See [Signing](#signing) below. |
| **UpgradeCode** | `0B78FFE3-FA7C-5DB2-88DE-DF314DA47381` (stable across versions) |
| **Files** | 32 |

---

## Install on Windows

Copy `build/LDI-Agent-OS-0.1.0.msi` (and the `.sha256` next to it) to the target machine.

### Verify the download

```powershell
Get-FileHash .\LDI-Agent-OS-0.1.0.msi -Algorithm SHA256
# Compare to the value in LDI-Agent-OS-0.1.0.msi.sha256
```

### Default install (per-user, %LOCALAPPDATA%)

Double-click the MSI. SmartScreen will warn ("Windows protected your PC") because the build is unsigned for this test cycle — choose **More info → Run anyway**.

Or from PowerShell:

```powershell
msiexec /i .\LDI-Agent-OS-0.1.0.msi /qb
```

Installs to `%LOCALAPPDATA%\LDI-Agent-OS\`. To verify:

```powershell
ls $env:LOCALAPPDATA\LDI-Agent-OS
```

### Install to the literal `~/LDI-Agent-OS/` (i.e. `%USERPROFILE%`)

The mission spec calls for `~/LDI-Agent-OS/`. Override `INSTALLFOLDER` at install time:

```powershell
msiexec /i .\LDI-Agent-OS-0.1.0.msi `
        INSTALLFOLDER="$env:USERPROFILE\LDI-Agent-OS" /qb
```

### Silent install (for Dan / Cowork-managed rollout)

```powershell
msiexec /i .\LDI-Agent-OS-0.1.0.msi /qn /l*v ldi-install.log
```

`ldi-install.log` will contain the full Windows Installer trace if support needs to debug a failure.

### Uninstall

```powershell
msiexec /x "{0B78FFE3-FA7C-5DB2-88DE-DF314DA47381}" /qb
```

(or via Settings → Apps → "LDI Agent OS" → Uninstall)

---

## Acceptance — what to check after install

The Tier 3 contract requires this tree exist under the install folder:

```
LDI-Agent-OS\
├─ .claude\
│  ├─ agents\                      (empty — Tier 0 lands here)
│  └─ skills\
│     ├─ ceo-juice-power-bi\SKILL.md
│     ├─ docx\SKILL.md
│     ├─ eautomate-billing-recon\SKILL.md
│     ├─ eautomate-inventory-query\SKILL.md
│     ├─ pdf\SKILL.md
│     ├─ saleschain-pricing-lookup\SKILL.md
│     └─ xlsx\SKILL.md
├─ build-engine\                   (5 empty subfolders)
├─ departments\                    (3 empty subfolders)
├─ orchestration\                  (empty — Tier 1 lands here)
├─ governance\                     (empty — Phase 2.5 lands here)
├─ plugins\                        (empty — Phase 9 lands here)
└─ shared\
   ├─ audit-log\
   │  ├─ README.md
   │  └─ activity.jsonl            (empty file; agents append JSONL)
   ├─ knowledge-base\              (5 stub markdown files)
   └─ templates\                   (4 placeholder markdown files)
```

PowerShell smoke-test:

```powershell
Get-ChildItem $env:LOCALAPPDATA\LDI-Agent-OS -Recurse -File | Measure-Object
# Expect: Count = 32
```

---

## Build the MSI from source (Linux host)

```bash
sudo apt-get install -y wixl msitools
cd LDI-Agent-OS/installer
./build.sh
# → build/LDI-Agent-OS-0.1.0.msi
# → build/LDI-Agent-OS-0.1.0.msi.sha256
```

Tested with `wixl 0.103` / `msitools 0.103` on Ubuntu 24.04. The build script:

1. stages `LDI-Agent-OS/` (minus the `installer/` folder) into `installer/payload/`
2. runs `wixl-heat` to harvest the payload into `wxs/payload.wxs`
3. runs `wixl` against `wxs/main.wxs` + the harvested fragment

`wxs/payload.wxs` is **regenerated on every build**. Do not hand-edit it.

### Bumping the version

Edit `VERSION` in `build.sh` **and** `Product/@Version` in `wxs/main.wxs`. Keep `UpgradeCode` (`0B78FFE3-…`) untouched — it's how Windows Installer recognizes upgrades. `Product/@Id="*"` auto-generates a fresh `ProductCode` per build.

### Known wixl 0.103 limitations applied here

- **No Start Menu shortcut yet.** wixl 0.103's `Shortcut` + `RegistryValue` + `RemoveFolder` combo would not build cleanly; deferred until we either upgrade wixl or build with WiX Toolset on Windows. Workaround: pin `%LOCALAPPDATA%\LDI-Agent-OS\` to Quick Access manually.
- **`MajorUpgrade` element not used.** Replaced with explicit `Upgrade` + `RemoveExistingProducts` in `InstallExecuteSequence`. Same effect, wixl-friendlier.

---

## Signing

This build is **unsigned**. For broad rollout (Phase 10, criterion #5: "Dan installs on a net-new machine"), sign the MSI with LDI's code-signing cert before distribution:

```powershell
# On a Windows host with the cert installed:
signtool sign /sha1 <thumbprint> /tr http://timestamp.digicert.com `
              /td sha256 /fd sha256 LDI-Agent-OS-0.1.0.msi
```

Raine owns the cert handoff. Do not distribute unsigned builds outside the build team.

---

## What this MSI does NOT do (yet)

These are deliberate omissions for v0.1.0, tracked against the master mission:

- ❌ No `~/LDI-Agent-OS` symlink/junction creation on the target machine.
- ❌ No PATH entries, no shortcuts, no Cowork plugin registration.
- ❌ No governance docs (Phase 2.5 paused pending source paths).
- ❌ No Build Engine sub-agents (Phase 3).
- ❌ No router / registry (Phase 4).
- ❌ No Matt's BA system (Phase 5).
- ❌ No `.claude/settings.json` (Phase 7).

Each gets added in subsequent versions. The `UpgradeCode` is stable so a v0.2.0 will replace this in place.
