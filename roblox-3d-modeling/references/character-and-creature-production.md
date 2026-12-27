# Character and creature production

## Shape and sculpt sequence
1. Define role, silhouette, proportions, target camera distance and rig type.
2. Block primary masses before facial detail, armor seams or surface noise.
3. Check silhouette in flat lighting and from gameplay camera distance.
4. Separate deforming anatomy from rigid attachments where this improves deformation.
5. Keep edge loops and topology around shoulders, elbows, hips, knees, jaw and other high-motion areas.
6. Test extreme poses early; do not wait until the final sculpt to discover deformation failures.

## Roblox handoff
- Confirm R6/R15/custom rig compatibility before skinning.
- Verify bone/joint names, bind pose, scale, transforms and animation retargeting in Studio.
- Use attachments for effects, tools and accessories where the target system expects them.
- Check silhouette, clipping, collision, material appearance and texture memory in the imported place.
- Preserve editable Blender source, export settings and provenance.

## Acceptance
Record triangle count, texture dimensions, material count, rig type, collision method and target devices. A render in Blender is not proof of correct Studio import or animation.
