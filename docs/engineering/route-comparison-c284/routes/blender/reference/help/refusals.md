# refusals

A refusal of the build is one line `C273-REFUSAL {...}` with the code, the part's key, the parameter and the
message: `invalid-value` (a part rejects a value) or `duplicate-key` (two parts share a key). Nothing is built and,
for `submit`, the accepted design is unchanged. Any other error in the design (a Python error, a missing `PARTS`) is a
failed build with the last lines of its traceback; the accepted design is unchanged as well.
