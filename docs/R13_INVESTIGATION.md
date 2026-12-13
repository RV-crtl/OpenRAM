# R13 engineering investigation — 13 December 2026

**HOLD — NOT FOR FABRICATION.** Main retains the R12 source. No release or manufacturing files have been approved.

## Native baseline (R12)

[Corrected native run 49088635487](https://github.com/RV-crtl/OpenRAM/actions/runs/49088635487): KiCad 10.0.8, 0 ERC findings, 0 DRC violations other than 84 unconnected items, 0 schematic parity issues. All 16 nominal mechanical checks and 288 pin assignments pass their automated audits. Ignored checks still require review. This is not a clean DRC.

## Reconstruction experiments

- Four whole-net trials and 18 short-route repair trials investigated congestion. An A4 candidate connected one additional pad group but increased modeled conductor length from 72.89 to 113.50 mm; it was not promoted. The other trials did not yield an accepted improvement.
- [R13 fanout-first branch](https://github.com/RV-crtl/OpenRAM/tree/r13-fanout-first), commit 5dcba6cd7112af3643ce5a702aef58e2a4f29715, replaces legacy routing with regular through-via dogbones on all 584 connected DRAM balls. Nominal local geometry: minimum modeled copper spacing 0.155685 mm; minimum hole-edge gap 0.60 mm. Board outline, footprints and pad assignments are preserved.
- [Native fanout seed run 49090286147](https://github.com/RV-crtl/OpenRAM/actions/runs/49090286147) confirms 0 ERC, 0 parity, 499 open items and 199 via-dangling warnings. The latter are the entire non-open DRC finding set. This is an intentionally incomplete routing seed, not an improvement in complete-board connectivity.
- Independent routing experiments: [existing-board repair](https://github.com/RV-crtl/OpenRAM/actions/runs/49090028672) and [fanout-first reconstruction](https://github.com/RV-crtl/OpenRAM/actions/runs/49090286156). Neither is approved or automatically merged.

## Procurement and release

The current Micron device has conflicting lifecycle evidence. Alliance AS4C1G8D4B-62BCN matches the nominal density, speed grade and package dimensions but indexed availability is poor; do not substitute it without full ballout, electrical, timing and SPD qualification. Intelligent Memory IM8G08D4GBBG-062I is another sourcing candidate, not an approved alternate. Current and future stock cannot be guaranteed. Maintain procurement HOLD.

Native DRC/connection closure, fabricator-confirmed controlled-impedance stack-up and gold-finger details, signal/power integrity, verified SPD, ignored-check review, BOM qualification, and independent engineering signoff remain mandatory. Prototype qualification is separate from authorization to fabricate a prototype. No numeric clearance rule has been relaxed for these trials.

No source is promoted merely because an autorouter returns a session. Review native DRC, parity, pad geometry, route topology, timing, reference plane use and procurement before promotion.
