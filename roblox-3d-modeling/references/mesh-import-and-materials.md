# Mesh import and material validation

## Before export
- Apply/record transforms and verify scale against a known Roblox reference.
- Check normals, smoothing, UV seams, tangents and non-manifold geometry.
- Remove hidden geometry and unused materials.
- Create simple collision proxies for gameplay props when detailed collision is unnecessary.
- Name objects and material maps deterministically.

## In Studio
- Import through the current Studio 3D Importer workflow.
- Verify orientation, dimensions, pivot, MeshPart collision fidelity and material appearance.
- Use SurfaceAppearance only with supported map slots and documented texture formats.
- Do not assume arbitrary Blender shader graphs, procedural nodes or custom shaders transfer.
- Inspect performance with the asset placed in a representative scene, not an empty test place.

Texture specifications: https://create.roblox.com/docs/art/modeling/texture-specifications
