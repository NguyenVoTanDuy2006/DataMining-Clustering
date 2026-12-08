# E3 pairing regression during Colab acceptance

The clean run at `01b5cce` executed all eight E1 code cells. AB3 failed
in the pairing cell with pandas `MergeError` because the final CSV has two
Full ACM records per seed at `9baadcb`, one from E1 and one from E3.
The original AB3 ACM Full records at `da524e0` are needed for AB3.

The loader now selects each recorded arm by run key and commit. The legacy
ACM controls were extracted from the CSV at `dc0973a`, filtered to the
exact ten Full keys and commits in the locked pair table. They are not
added to the final benchmark inventory.

Local verification reproduced 10 ACM and 10 Wiki pairs for each of AB1,
AB2 and AB3. Both run key columns matched the locked pair table, and all
ACC, NMI and ARI deltas matched within `1e-10` percentage points. The
three existing ablation unit tests also passed.
