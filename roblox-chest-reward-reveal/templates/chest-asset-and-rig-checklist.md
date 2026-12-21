# Chest Asset and Rig Checklist

## Blender source
- [ ] Source .blend duplicated before edits.
- [ ] Base and lid are separate named objects.
- [ ] Decorations are parented to the correct moving object.
- [ ] Lid origin/pivot is on the hinge axis.
- [ ] Transforms, normals, scale and forward orientation checked.
- [ ] UVs and material groups are intentional.
- [ ] Collision geometry is simple and separate from visual detail.
- [ ] External assets have provenance/license notes.

## Roblox import
- [ ] Base and lid bounds/orientation checked in a test place.
- [ ] Base anchored/assembled according to the selected mechanism.
- [ ] Attachments share exact hinge position and aligned axes OR lid uses the intended Motor6D.
- [ ] No conflicting WeldConstraint/Motor6D/HingeConstraint.
- [ ] Lid clears nearby walls, floor and player capsule.
- [ ] Prompt is reachable and touch/gamepad friendly.

## Production decision
- Chest policy: per-player / shared / one-time / reusable / timed
- Motion: HingeConstraint / Motor6D animation
- Server interaction path:
- Reward service and idempotency key:
- Animation markers:
- Cleanup owner:
