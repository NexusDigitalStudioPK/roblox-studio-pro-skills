# Sprite Sheet QA Checklist

## Source and grid
- [ ] Source file retained unchanged.
- [ ] Canvas dimensions recorded: [W] × [H].
- [ ] Grid recorded: [C] columns × [R] rows.
- [ ] Cell dimensions are exact integers: [CELL_W] × [CELL_H].
- [ ] Width and height divide evenly by grid.
- [ ] Frame order documented (left-to-right / top-to-bottom or explicit map).
- [ ] No gutters, borders, labels, frame bleed or accidental crop.

## Visual consistency
- [ ] Pivot / origin is stable across every frame.
- [ ] Silhouette scale and camera remain consistent.
- [ ] No unexpected palette, line-weight or style drift.
- [ ] First, middle and last frames read at actual in-game size.
- [ ] Motion has anticipation, peak and readable decay.
- [ ] No unintended flicker, duplicate frames or abrupt jump.

## Alpha and image integrity
- [ ] Alpha channel inspected; checkerboard is not baked into pixels.
- [ ] No black/white matte fringe or halo.
- [ ] No stray pixels outside the intended silhouette.
- [ ] Transparent padding is consistent.
- [ ] Lossless master and optimized derivative saved.
- [ ] File size and current Roblox import constraints checked.

## Runtime acceptance
- [ ] Correct frame count and playback duration.
- [ ] No out-of-range frame indices.
- [ ] Playback stops/cancels when effect ends.
- [ ] Image is not stretched or rotated incorrectly in Studio.
- [ ] Mobile / low-resolution readability checked.
- [ ] Asset provenance and usage rights recorded.

## Result
- Status: [PASS / REPAIR / REJECT]
- Defects:
- Repairs performed:
- Reviewer:
- Evidence path:
