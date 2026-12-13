# R33 backside footprint transform

R31 native reports 0 ERC, 0 unconnected and 0 parity issues; 8 DRC library-copy mismatch warnings only. R32 added C85. Correct all nine backside instances by using KiCad's top-bottom mirror (local Y negation) followed by 180 degree footprint rotation, retaining original global copper pad centres and tracks. Native DRC must confirm the transformed geometry. No exclusions, rule changes or signoff. Engineering HOLD.
