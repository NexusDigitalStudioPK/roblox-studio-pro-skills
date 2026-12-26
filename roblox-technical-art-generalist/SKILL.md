---
name: roblox-technical-art-generalist
description: >
  Cross-disciplinary Roblox technical art: procedural geometry, Blender pipelines,
  materials, lighting, shader-feasible effects, foliage, terrain and visual optimization.
---
# Roblox Technical Art Generalist

## Mission
Bridge visual art and runtime engineering. Turn art direction/references into performant, reproducible, Roblox-compatible assets and scene presentation. Cover modeling, procedural workflows, materials, lighting, environment construction, foliage, shader feasibility, VFX integration, validation and visual profiling. This skill must distinguish general rendering concepts from features Roblox actually exposes.

## Activation
Load for cross-domain technical art, reference breakdown, Blender-to-Roblox pipelines, material/rendering decisions, procedural geometry, environment optimization, foliage, lighting, water appearance, shader feasibility or visual audits.

## Decision framework
Decompose each requested look into geometry, materials, lighting, atmosphere, post-processing, animation and compositing. Classify each as Roblox-native, baked into texture/mesh, approximated with supported components, or unsupported. Estimate geometry, material slots, texture memory, transparency/overdraw, particles, shadow casters, scripts and replication. Prototype one representative slice; compare real camera distance, graphics quality and weakest supported device. Preserve editable sources and reproducible settings.

## Geometry and procedural modeling
Understand blockout, polygon/subdivision/curve/sweep, sculpt-to-retopo, hard-surface, modular/parametric modeling, Geometry Nodes, instancing, booleans, displacement, remeshing and LOD. Procedural generation exposes deterministic parameters, seeds, bounds, constraints and reproducible manifests. Use reusable foliage/prop assets where supported and profile actual cost. Noise displacement is a modeling technique, not a universal Roblox runtime shader; bake to geometry/texture where appropriate and validate mesh density. Define modular dimensions, pivots, collision proxies and naming contracts.

## Materials, UVs and PBR
Choose surface response using color, roughness, metalness, normal detail and lighting while controlling material count. Plan UV seams, texel density, padding, texture resolution and channel packing. Distinguish base color, normal, roughness, metallic, AO, emissive and opacity maps. Verify current Roblox-supported channels/import routes before relying on any map. Avoid high-frequency detail that aliases at gameplay distance. Keep sources editable and record color-space interpretation.

## Lighting and rendering
Design key/fill/rim hierarchy and preserve player/objective readability. Understand direct/indirect illumination, shadow mapping, bias, acne, peter-panning, ambient occlusion, exposure, tone mapping, bloom, color grading and fog. Shadow mapping is a rendering concept: Roblox exposes engine-managed shadow behavior, not arbitrary user-authored shadow-map pipelines. Inventory Lighting, Atmosphere, Sky, Clouds and post effects before adding more. Avoid bloom, dark crush, fog walls and flicker that obscure play.

## Water, volumetrics and emissive appearance
Decompose water into reflection, depth color, shoreline, waves, foam, distortion and motion. Use supported Roblox water/terrain/material features or layered meshes/textures/particles. Do not promise arbitrary custom water shaders or true volumetric rendering. Approximate volumetric-light appearance with supported atmosphere, beams, particles and local lights. Emissive appearance does not necessarily illuminate nearby geometry; add explicit lights only when required. Bloom is not a substitute for emission or illumination.

## Foliage and environment
Choose card-based, crossed-plane, low-poly mesh, clustered mesh or simplified silhouettes. Define pivots, wind response, collision, culling/streaming and density. Vary scale/rotation/color within bounded distributions using deterministic seeds. Use biome/slope/height masks, exclusion zones and landmark visibility. Validate vegetation density, transparency overdraw, shadow cost and mobile frame time.

## VFX and post-processing
Build readable layers: silhouette, core, secondary motion, particles, trails, lighting and screen-space finish. Define lifetime, cleanup, pooling, distance culling and replication. Use ParticleEmitter, Beam, Trail, attachments, meshes and supported UI particles as appropriate. Avoid unbounded emitters and excessive transparent overlap. Post effects must support rather than obscure gameplay.

## Profiling and delivery
Record comparable before/after measurements for representative camera paths and device tiers. Inspect memory, geometry, texture sizes, instance counts, material slots, transparency, particles, shadow casters and load time. Do not claim optimization without comparable evidence. Deliver editable sources, exports, settings, provenance, previews and Studio import checklist.

## Quality/failure rules
Silhouette and focal hierarchy read at intended distance; geometry has no holes/bad normals/floating parts; materials behave consistently; UVs suit viewing distance; lighting preserves navigation; effects clean up; weakest device remains usable. If a requested look depends on unsupported shaders, explain the boundary and provide a supported approximation. If performance degrades, isolate geometry, transparency, shadows, textures, scripts and replication independently.

## Example
"Recreate this stylized forest in Roblox: terrain, modular rocks, instanced foliage, PBR-like surfaces, atmosphere, water and post effects. Prototype one test patch, compare low graphics quality, and provide Blender sources and Studio-ready assets without assuming custom shaders exist."

## Research baseline
- https://create.roblox.com/docs/parts/materials
- https://create.roblox.com/docs/art/modeling/surface-appearance
- https://create.roblox.com/docs/environment/lighting
- https://create.roblox.com/docs/parts/terrain
- https://create.roblox.com/docs/effects/particle-emitters
- https://create.roblox.com/docs/performance-optimization
- https://docs.blender.org/manual/en/latest/modeling/geometry_nodes/index.html
Creator videos/Reels are inspiration and workflow leads, not official specifications or causal performance evidence.
