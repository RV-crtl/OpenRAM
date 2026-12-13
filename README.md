# OpenRAM D4 — R14

**Engineering HOLD — NOT FOR FABRICATION.** Full-size 288-contact DDR4 UDIMM; 8 GiB single-rank x64 base target. 3200 MT/s is not validated.

## Current native baseline

[KiCad 10.0.8 run 49097877419](https://github.com/RV-crtl/OpenRAM/actions/runs/49097877419) tested source commit `10ded1a5e5dddb290153c7c5ac5f0e1e7019ef28`, now on main.

| Check | R12 | R14 |
|---|---:|---:|
| ERC violations | 0 | 0 |
| DRC violations excluding unconnected items | 0 | 0 |
| Unconnected items | 84 | 83 |
| Schematic parity issues | 0 | 0 |

R14 adds a verified ground plane escape for J1 contact 246, with local SA0 and PARITY detours. The native JSON reports and zone-filled board were saved. Geometry and pin-map tests passed. [Repair record](docs/R14_power_repair.md). The fabrication gate correctly fails.

The complete current CAD sources are in [project/](project/); the [R12 archive](source/OpenRAM_D4_R12.zip) is historical only. Two independent router trials ran out of their initial 240-second budgets before saving sessions; revised [existing-board trial](https://github.com/RV-crtl/OpenRAM/actions/runs/49097370658) and [fanout-first trial](https://github.com/RV-crtl/OpenRAM/actions/runs/49097374292) use a larger job budget and skip redundant fanout, with isolated network and native DRC checks. Experimental branches are not manufacturing sources.

Release requires complete connectivity, review of ignored checks, fabricator-qualified stack-up/impedance and gold-finger details, SI/PI and timing, verified SPD and qualified BOM. No purchases, fabrication, or host insertion until release.
