<!-- Generated from ontokin/authoring/registry.py. -->

# preview

preview renders the accepted revision (or a named one) with Blender: one contact sheet with the front, side, rear and three-quarter views, each labelled. The image is returned to you; a larger copy stays on disk. The framing fits the object's projected bounds to both image dimensions with a margin. It is kept between previews while the object still fits it, so that a change of size stays visible; when the object no longer fits, the result says framing: changed with the reason and frames the whole object afresh. fresh_framing: true frames again on request. Each image names its revision; a preview of an older revision is marked stale. A preview is for looking, not proof of geometry.

Operations: preview.
