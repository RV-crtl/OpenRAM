# R19 engineering qualification (HOLD)

[Native run 49119809443](https://github.com/RV-crtl/OpenRAM/actions/runs/49119809443) tested R19 CAD commit c85277b6b7333705d20c8aa232f0c43c9808c537: KiCad 10.0.8 zero ERC/DRC/unconnected/parity findings; 16 nominal mechanical checks and 288 connector net assignments pass. Source PCB SHA256 5d5d0c40b3e0ed2a44f9083cccfe560d059492d87a4fc24d43f82a4a7ded39b6. Native filled PCB SHA256 fc339c1c9c1d91d9ea8e56970986d32d24286f75a31a599df00f10e627996a03.

R19 geometry-only optimisation: 10 DQS detours and 35 shortcuts; 90 old and 120 new track segments; 5740 tracks, 1137 vias and 1333 pads. No modeled connectivity regressions, no new modeled clearance violations. 88/88 data/strobe/mask and 240/240 command/clock paths resolved. Worst DQS skew 27.832 to 19.750 ps; mean 12.961 to 8.125 ps; worst byte-lane delay span 110.736 to 110.237 ps. This is not coupled SI, timing closure or evidence of speed. Some individual lane metrics worsen. Nominal DRAM/SPD reference pin check 633/633; 220/220 BOM reference coverage. Exact device package qualification remains open.

Preliminary 2D isolated cross-section screening (not an approved stack-up): 8-layer symmetric candidate, 35um outer copper and 18um inner, 70/65/431.5/65/431.5/65/70um dielectric gaps, assumed Er4.05, mask 12um each; nominal 1.4mm total. Model 48.21–49.10 ohm SE, 84.81–85.26 ohm for hypothetical 0.15mm pair gap. Real DQS gap varies; no field extraction, no approval. No CAD stack-up change.

All procurement remains HOLD. Original Micron DRAM lifecycle conflict; Alliance AS4C1G8D4B-62BCN and ST M34E04-FMC9TG are sourcing candidates, not approved replacements. No approved SPD binary.

Release gates now distinguish prototype fabrication and production: both require exact-revision electrical, BOM, stack-up, SI/PI, SPD, mechanical/DFM, ignored-check and independent review evidence; production additionally requires prototype qualification. No approval flags changed. No Gerber release or purchase authorization. R17 remains main; R19 stays in isolated candidate branch until coupled SI and independent review.
