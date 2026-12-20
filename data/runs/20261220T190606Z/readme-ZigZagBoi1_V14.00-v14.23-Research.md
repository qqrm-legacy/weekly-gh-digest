<div align="center">

# PS5 Firmware 14.00 to 14.23 Jailbreak Research

**Open, evidence-graded research toward a tethered PlayStation 5 jailbreak on firmware 14.00 to 14.23.**

WebKit userland exploitation, kernel attack-surface analysis, and a reproducible probe-and-evidence workflow.

[![Firmware](https://img.shields.io/badge/firmware-14.00--14.23-00439C)](findings/state/STATE.md)
[![Milestone](https://img.shields.io/badge/milestone-100%25-brightgreen)](findings/PROGRESS_AUDIT.md)
[![Code exec](https://img.shields.io/badge/code%20exec-proven%20on%20retail%2014.00-brightgreen)](findings/state/STATUS.md)
[![14.00 kernel R/W milestone](https://img.shields.io/badge/14.00%20kernel%20R%2FW%20milestone-100%25-brightgreen)](findings/RETAIL_14_00_KERNEL_RW_2026-12-18.md)
[![Fat PS5](https://img.shields.io/badge/fat%20PS5%20(CFI--1000)-supported-brightgreen)](#fat-ps5-support)
[![POCs](https://img.shields.io/badge/proof--of--concept-writeups-informational)](POCs/)

</div>

---

> [!TIP]
> **New here? Start with the [proof-of-concept writeups in `POCs/`](POCs/) and the [retail 14.00 kernel R/W result](findings/RETAIL_14_00_KERNEL_RW_2026-12-18.md).** Older POCs describe earlier stages and retain their original evidence grades.

## What is in this drop

Legend: **[PROVEN]** demonstrated on a real console, **[ANALYSIS]** designed or decompiled but not yet run on hardware, **[REPORTED]** asserted in notes or external, **[CLOSED]** tested and ruled out.

### Proven on retail hardware

- **[PROVEN] Kernel read/write and ELF proof on retail 14.00.** The integrated `probe730` run reached `P730F hit=1024`, GPU physical write with matching flag readback (`P730G2 match=1`, `P730K verifyOk=1`), and compiled ELF execution (`P730JX CODEEXEC=1`, `VERDICT 79`). The **14.00 kernel R/W demonstration milestone is 100% complete**. See [the local evidence report](findings/RETAIL_14_00_KERNEL_RW_2026-12-18.md) and [integrated source](exploit/motosquid-14.00/).

- **[PROVEN] Fat PS5 (CFI-1000) support.** Launch model consoles hit with two calibration fixes: `winner_anchor=43` (WebKit heap layout differs from slim) and `fdAlign` compensation for `firstDup=17`. Approximately 3 fires after a fresh reboot. See [Fat PS5 Support](#fat-ps5-support) below.

- **[PROVEN] WebKit code execution on retail 14.00.** The chain fired six separate times in one 15 minute window with real `getpid` verdicts (PIDs 91, 92, 175, 79, 80, 157). See [`findings/state/STATUS.md`](findings/state/STATUS.md).
- **[PROVEN] Forged-vtable RIP control on 14.00.** A six-part plant walks oracle to client to self to vtable and returns cleanly through an attacker-planted `CSSFontFaceSet` client vtable slot. 16 clean controlled returns banked, survival jumps from roughly 8% walk-only to roughly 50% with the plant.
- **[PROVEN] In-process arbitrary read on 14.00** via the CSS style-read oracle, used to read live function pointers out of `.data.rel.ro` vtables.
- **[PROVEN] Real syscalls executing from the ROP chain on 14.00:** `shm_open(SHM_ANON)`, `mmap(RW)`, `mmap(PROT_RWX)`, `socket(AF_INET, SOCK_DGRAM)`, `sendto` (confirmed by actual UDP exfil data), `nanosleep`, and a PS5 notification request, all driven from the chain.
- **[PROVEN] KRECON on retail 14.10.** Read-only recon through the ROP pivot read the kernel build string straight out of kernel memory: `r230171/releases/14.10 Sep 28 2026 02:18:33`, with zero kernel R/W used. See [`findings/state/KRECON-14.10-RESULTS.md`](findings/state/KRECON-14.10-RESULTS.md).
- **[PROVEN] Worker-thread hijack for concurrency on 14.00** without `thr_new`: pre-sandbox Worker threads are located and their saved return address is redirected to run a ROP chain on `postMessage`.
- **[PROVEN] Deterministic ~4 KB heap reclaim at a known address** on the 14.00 bench, giving an in-bounds fake `CSSFontFaceSet`.
- **[PROVEN] FontFace UAF foothold:** a 192-byte `ArrayBuffer` reclaims the freed `CSSFontFace`; the engine writes two live heap pointers at `+0x58` and `+0x68` that script reads back. 100% reclaim on a known-good 14.10 board across 10 boots.

### The exploit chain, shipped as runnable code

- The complete WebKit to userland chain lives in [`exploit/`](exploit/) and [`document/en/ps5/`](document/en/ps5/): the FontFace UAF and userland arbitrary read/write in `arw.js`, native-call dispatch in `call.js`, the ROP builder in `rop.js`, the staging allocator in `arena.js`, recon and probes in `boot.js`, and the kernel exploit + ELF loader in `payload.probe730.js`.
- **Per-firmware WebKit gadget offsets, already calibrated** for 13.60, 14.00, and 14.10, with matching heap-geometry calibration files. The loader auto-selects by firmware. Adding a new firmware is one offsets file plus one calibration file.

### The kernel bug arsenal

- **[ANALYSIS] IPMI H5 double-free (lead target):** a disconnect versus connect race over syscall 622 frees a `ConnectRequest` while the connecting thread still holds a raw pointer to it. Full struct layout, zones, and a reclaim plan are in [`findings/kernel/ipmi_h5_exploitation_plan.md`](findings/kernel/ipmi_h5_exploitation_plan.md).
- **[ANALYSIS] AIO P9-2 race:** `aio_submit_cmd` (669) tears down a re-looked-up AIO group on its error path without a null or state check.
- **[ANALYSIS] sysctl OID kind-flip kernel R/W delivery:** flip one `oid_kind` byte to make a read-only OID writable, then redirect `oid_arg1`.
- **[CLOSED] honest negative results too:** the AIO 662 "double-free" was shown to be a double-STATUS, the Relapse `aio_multi_wait` race is lock-closed on 14.00, and 12+ FreeBSD CVEs were assessed and found blocked, dead, or unreachable. 80+ dead ends are documented with root causes so you do not waste weeks re-walking them.

### The raw corpus

- **4,050 probe files** in [`probes/`](probes/): 3,544 Lua, 402 HTML, and 97 JavaScript scripts that ran live against the console.
- **417 decompiled kernel functions** in [`details/kernel-decomp/`](details/kernel-decomp/): 145 ioctl handlers, 130 IPMI handlers, and 70 syscall functions.
- **5,927 capture files** in [`details/`](details/), including 71 live beacon logs and the durable event history.
- **420+ findings documents** in [`findings/`](findings/), each graded `[M]` measured, `[R]` reported, or `[I]` inferred.
- An **offline test suite** (`python tools/verify_offline.py`) that checks the tooling and offset data with no console attached.

### Hardware research

- **[PROVEN] A working PS5 USB gadget** (Raspberry Pi Zero W) enumerates a DualSense clone on the console using a real captured 289-byte HID report descriptor.
- **[ANALYSIS] Decompiled HID and USB driver dispatch** (`/dev/hid`, bluetooth HID, usb, usbc, usbdev), with `/dev/hid` and `/dev/usbctl` confirmed reachable from the WebKit sandbox on 14.10.

## Fat PS5 Support

Fat/launch PS5 consoles (CFI-1000 series) have a second physical memory pool (pool 10) that slim models lack. This causes the standard fd-table reclaim to miss freed donor pages. Two calibration changes fix it:

| Fix | Slim | Fat |
|-----|------|-----|
| `winner_anchor` | 41 | **43** |
| `firstDup` | 14 | **17** (fdAlign compensates automatically) |

Hit rate: approximately 3 fires after a fresh reboot on fat PS5. The `fdAlign` patch measures `firstDup` at runtime and adjusts the fd table geometry to match the proven layout.

## Current work: MarHEN (full jailbreak)

On retail 14.00, `probe730` has demonstrated kernel R/W, Debug Settings, JIT and compiled ELF execution, and a second bench independently reproduced the chain (PID 83). The shipped payload also carries MarHEN's full ucred patch (prison0, full Sony caps, auth ID), the filesystem escape (`fd_rdir`/`fd_cdir` = rootvnode), and the Debug Settings flag writes. The fat PS5 (CFI-1000) escalation is **reported** by the repo owner with readback values in commit `ea5c5fdbf`; no raw capture of that specific run is committed, so it is [R], not [M].

Still open: FSELF/FPKG verification bypass (no shipped hook) and reliability work (hit rate, slim/fat coverage). Everything is tethered — reboot clears the patches. See the [post-MarHEN reconciliation](findings/POST_MARHEN_STATUS_RECONCILIATION_2026-12-19.md) for evidence and firmware scope. Offline audits and scrubbed captures are welcome; open an issue or reach out.

## How you build your own from here

Everything above is yours to clone, read, run offline, and extend.

1. Clone, run `python tools/verify_offline.py`, and read [`findings/state/STATE.md`](findings/state/STATE.md) then [`findings/INDEX.md`](findings/INDEX.md).
2. Start in the code at [`exploit/motosquid-14.00/document/en/ps5/src/webkit/arw.js`](exploit/motosquid-14.00/document/en/ps5/src/webkit/arw.js), then `native/call.js`, `rop.js`, and `poc/payload.probe730.js`.
3. Pick your kernel path from [`findings/kernel/`](findings/kernel/) and the 417 decompilations backing it.
4. Serve to your console on your LAN with `python exploit/motosquid-14.00/host.py --ip <your-lan-ip>` and iterate.

> [!IMPORTANT]
> **Tethered only.** Reboot clears all kernel patches. Run the exploit again after each reboot. Secure Boot prevents persistence.

## Repository layout

| Path | Contents |
|------|----------|
| [`POCs/`](POCs/) | Graded proof-of-concept writeups, one per demonstrated stage. Start at [`POCs/README.md`](POCs/README.md). |
| [`exploit/`](exploit/) | The exploit chain: `webkit/` (UAF to userland R/W), `native/` (ROP, native calls, kernel payload), `firmware/` (per-version offsets and calibration). |
| [`document/en/ps5/`](document/en/ps5/) | Integrated MotoSquid exploit chain with fat PS5 patches and MarHEN additions. |
| [`probes/`](probes/) | Every probe script, grouped by type. Start at [`probes/INDEX.md`](probes/INDEX.md). |
| [`findings/`](findings/) | All written findings and audits. Start at [`findings/INDEX.md`](findings/INDEX.md); kernel analysis in [`findings/kernel/`](findings/kernel/). |
| [`details/`](details/) | Raw dumped console data: captures, `kernel-decomp/` decompilations, scrubbed `console-logs/`. |
| [`tools/`](tools/), [`tests/`](tests/) | Offline analysis and the verification harness. |
| [`evidence/`](evidence/) | Console logs from verified runs. |

## Firmware coverage

| Firmware | WebKit code exec | Kernel R/W | Debug Settings | ELF loader |
|----------|:---:|:---:|:---:|:---:|
| **14.00** | Proven | Proven | Proven | Proven |
| 14.01, 14.02 | Expected (same WebKit) | Untested | Untested | Untested |
| 14.10 | Proven | Untested | Untested | Untested |
| 14.20, 14.22, 14.23 | Analysis only | Analysis only | Analysis only | Analysis only |

<!-- RESEARCH_PROGRESS:START -->
## Research progress

[![14.10 evidence-weighted milestone estimate: 90/100](findings/images/research_progress.svg)](findings/PROGRESS_AUDIT.md)

**90/100 (~90%) on a subjective, evidence-weighted milestone rubric.** This is not a measured percentage of unknown exploit work, time remaining, or probability of success. **Kernel read/write is in active development on 14.10, not yet verified end to end on device.** Hypervisor bypass is excluded from this score.

| Milestone | Points earned / weight |
|---|---:|
| 14.10 research environment | 10/10 |
| Probe tooling and captured evidence | 10/10 |
| Target characterization | 15/15 |
| Kernel attack surface mapping | 10/10 |
| WebKit / JSC attack vector | 10/10 |
| Exploit infrastructure | 5/5 |
| Userland code execution / ROP toward syscall past CFI | 12/12 |
| Validated 14.10 kernel vulnerability | 8/10 |
| Demonstrated 14.10 kernel read/write | 6/10 |
| Repeatable complete kernel exploit | 4/8 |

Audited 2026-12-10. [Evidence and counting rules](findings/PROGRESS_AUDIT.md) · [Machine-readable rubric](findings/progress.json) · [Website](https://marwanmohamed.ca/researchps5#research-progress)

**Honesty note:** This is a self-assessed research milestone, not a probability of success. Kernel read/write is not yet verified end to end on a retail 14.10 console. 13.60 artifacts do not by themselves establish 14.10 exploitability.
<!-- RESEARCH_PROGRESS:END -->

## Contributing

Independent replication is the most valuable contribution. Please:

- bring **evidence**, a probe and the console capture it produced, and grade it (`[M]` measured, `[R]` reported, `[I]` inferred);
- keep contributions **scrubbed** of IPs, MACs, URLs, console identifiers, keys, and personal data (see the checklist in [`CLAUDE.md`](CLAUDE.md));
- keep the offline suite green (`python tools/verify_offline.py`).

See [`CONTRIBUTING.md`](CONTRIBUTING.md) for details.

## Scope, safety and legal

This is **defensive and educational security research** into the PlayStation 5 platform: vulnerability analysis, reverse engineering, and exploit development for interoperability and homebrew, on the researcher's own consoles on an isolated LAN.

- No piracy, no DRM circumvention for copyright infringement, and nothing that targets other people's consoles or online services.
- A successful chain is **tethered only**, because Secure Boot prevents persistence.
- Use at your own risk. Modifying your console can brick it and voids warranties.

## Credits

Built on the work of the wider PS5 research scene. The userland code-execution technique, kernel R/W chain, and several offsets derive from public scene research. Thanks to every tester and contributor who ran a bench or a replication over the weeks this has been public:

- [MotoSquid/PS5-14.00-Debug-Menu](https://github.com/MotoSquid/PS5-14.00-Debug-Menu) for probe722 through probe730, the full exploit chain
- [mja00](https://github.com/mja00) for the 14.00 writeup and GPU stale-PTE kernel R/W technique
- [Andrew-dll/galberik-userland](https://github.com/Andrew-dll/galberik-userland) for the WebKit userland exploit
