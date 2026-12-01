# C278 comparison code

`compare.py` compares the following with the references and tolerances of
[REFERENCE-AND-TOLERANCES.md](../REFERENCE-AND-TOLERANCES.md):

- captures in the format of [CAPTURE-ROUTE.md](../CAPTURE-ROUTE.md): the falling box and its
  control, the pendulum, the replay, the capture route test and the identity;
- the calibration import's measurement.

Every engine value is converted into source frames by the declared conversion. Rotations are
compared as matrices, so a quaternion and its negative count as one orientation.

`test_compare.py` holds the focused tests. Their controls alter actual capture bytes and must
fail: a sample moved beyond its tolerance, a time offset by one step, a rotated sample, the wrong
gravity, a point-mass motion, a separated hinge, a tilted axis, a replay that differs or lacks a
sample, a missing, duplicated, unknown or exchanged identity, a mirrored conversion, and a pivot
baked to the scene origin.

```sh
.venv/bin/python -B -m unittest discover -s docs/engineering/unreal-trial-c278/compare -v
```
