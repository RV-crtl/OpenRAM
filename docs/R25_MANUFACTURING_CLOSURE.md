# R25 manufacturing closure — verified engineering work, not release

Parent: R24 on r23-return-paths (PCB blob 3fd000ef262c70656a1af0904e0e6ea45b98d323). R25 board commit 9b97251cb0186d5e947310b72fc5d2c28875c644, blob 474edcb8e332baffbefd4461eb532d2598684cc1. Native run https://github.com/RV-crtl/OpenRAM/actions/runs/49143767289 (completed; native electrical PASS, manufacturing release gate correctly FAILS).

## Copper compaction

105 disjoint pairs of same-net, same-layer, same-width, exactly collinear tracks meeting at a degree-two endpoint (no via at endpoint) were merged; one 0.4351 mm VDD B.Cu segment was wholly contained in another same-net, same-width segment and removed. Coordinates compared using integer micrometres/1000 (1 nm); exact cross product and dot product. 5853 -> 5747 track objects; 243.987935608 mm of merged centerline preserved. Total summed centerline decreases only by 0.4351 mm of overlap. No new copper, rerouting, vias or footprints. This is a CAD complexity improvement, not an SI or yield improvement. Native KiCad CI confirmed zero ERC and DRC violations, zero unconnected items and zero schematic parity issues with zone refill. No changes to R24 baseline or main.

## Alternate DRAM ball assignment screen

Source: Alliance Memory AS4C1G8D4B / AS4C512M16D4B Rev 1.0 Sept 2024, Fig. 4 and 8, https://www.alliancememory.com/wp-content/uploads/2025/03/AllianceMemory_AS4C512M16D4B_AS4C1G8D4B_8Gb_DDR4_Datasheet_Rev1.0_Sep2024.pdf . Checked parsed figure against all eight R25 FBGA78 footprints, normalizing VDDQ to VDD and VSSQ to GND, and lane-local DQ/DQS/DM/ZQ; assumptions: single-die x8, no TDQS, TEN held low, unused stack signals and A17 NC. 624 pads inspected, 0 net mismatches, 624 lands at 0.42 mm diameter. Figure screenshot retrieval failed, so this is a text-derived independent screen, not formal pin approval. Manufacturer drawing uses 0.525 +/-0.05 mm balls on 0.47 mm SMD ball pad in its drawing; current PCB has 0.42 mm copper pads and nominal 0.025 mm mask clearance per side. Do not assume the same outline means a drop-in assembly match. Require package-specific land/paste/mask DFM, clearance and solder joint qualification. Do not blindly enlarge pads.

## Procurement/cost

DigiKey AU https://www.digikey.com.au/en/products/detail/alliance-memory-inc/AS4C1G8D4B-62BCN/25603006 retrieved page listed AU$185.95 ex GST each at quantity 1 and zero stock, while indexed snippets showed 210. Stale/conflicting stock: no availability approval. Eight at the listed one-unit tier would be AU$1487.60 before GST, PCB or assembly. Economically unsuitable at that price. Manufacturer also lists AS4C1G8D4D-62BCN 7.5 x 10.5 mm with IBIS; separate candidate only, needs package and ball map qualification: https://www.alliancememory.com/as4c1g8d4d/ . Keep all purchases HOLD.

## Remaining gates

CA/CK fly-by reconstruction and coupled SI, DQ/DQS timing, approved stackup/impedance and return paths, PDN, SPD programming/readback, qualified affordable supply, MO-309 socket/bevel/hard gold/assembly, independent review. No fabrication or host insertion. 3200 MT/s remains a target only.
