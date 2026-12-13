# R16 routing cleanup — engineering HOLD

R15 native run 49101260495: 0 unconnected, 0 ERC, 0 parity, 5 DRC warnings. R16 removes two unused signal vias, prunes five dead track segments on BA0/ODT0, and consolidates two closely spaced GND vias by joining the remaining via to the front copper. All modeled pad groups retained, zero modeled opens; 16 geometry and 288 pin-map checks pass. Native verification required; timing, stack-up, SI/PI, BOM and manufacturing sign-off remain pending. Do not fabricate.
