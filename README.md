# MathLab structured-sensing review package

Govind Ramanan is the release contact. Read the exact scope, references and substantive AI disclosure before citing this result. Start with NOTE.md. ALL_PERIOD_PROOF.md and ENDPOINT_AND_CROSSING_PROOF.md give separate written reconstructions.

Python 3 standard library checks:

    python3 verify_crossing.py
    python3 verify_first_period6.py
    python3 verify_high_noise.py
    shasum -a 256 -c SHA256SUMS

The first two scripts certify the isolated switching interval and exhaustion of all earlier period-six competitors, respectively. The third verifies the finite list of gap variances for the asymptotic comparison. These checks use only exact rational arithmetic.

The supporting Lean file checks decrease of the coefficient polynomial and both rational bracket signs. The file was replayed with Lean/Mathlib in the pinned Formal Conjectures environment, using `lake env lean /absolute/path/NoiseCertificate.lean`. The decreasing theorem's axioms are propext, Classical.choice and Quot.sound. The combinatorial packing and transition certificates are supplied as written proof and exact Python replay.

The archive bundles original MathLab material only and grants no additional reuse license. It does not bundle Lean or Mathlib.
