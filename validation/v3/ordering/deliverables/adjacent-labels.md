# All 11 gaps can give different ordered pairs

The maximum is **11**. A row of 12 slots has only 11 gaps, since the last slot has no successor. Each gap can contribute at most one new pair.

This row uses each label three times.

`A D A C D C A B D B C B`

Reading its gaps from left to right gives

`AD DA AC CD DC CA AB BD DB BC CB`

All 11 pairs have unequal entries and are distinct. The only missing type is `BA`.

## Adding a label

For every integer $k \ge 3$ with $k-1$ copies of each of $k$ labels, the maximum is **$k(k-1)-1$**, the number of gaps.

Start with `AB`. To add a new label `Z`, replace the first occurrence of each old label `X` by `XZX`. For example, adding `C` gives `ACABCB`, and adding `D` next gives the row above.

Each replacement starts and ends with `X`, so every old gap keeps its pair. The new gaps give `XZ` and `ZX` exactly once for each old label. Thus every gap still gives a distinct unequal pair. If there were $m$ labels with $m-1$ copies each, every old label gains one copy and `Z` appears $m$ times. This gives the required counts for $m+1$ labels and proves attainment by induction.

*SELF-CHECK (no independent context).* From the project root, run `python inquiry/verify.py` to check the displayed row against the [recorded output](../inquiry/verification.txt).
