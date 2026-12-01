# C278 reference calculations

`references.py` holds the free-fall closed form and its stepping bound, and the
compound-pendulum reference. The pendulum reference integrates the actual declared body about its
hinge, never a point mass. `test_reference.py` holds the focused tests:

```sh
.venv/bin/python -B -m unittest discover -s docs/engineering/unreal-trial-c278/reference -v
```

These are references only. Nothing computed here is entered as captured motion (REQ-017).
