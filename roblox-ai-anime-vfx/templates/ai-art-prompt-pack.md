# AI Artwork Prompt Pack — Roblox Anime VFX

Use one prompt per asset layer or frame. Keep the effect original. Never rely on a prompt alone to prove transparency, animation, licensing, or Roblox import compatibility.

## 1. Hero silhouette — reusable base
Create an original [ELEMENT / ATTACK] 2D anime combat VFX asset for a Roblox game. Show only one isolated [SLASH / ARC / BURST / SIGIL / WAVE] with a clear readable silhouette at small in-game size. Visual identity: [THEME], palette [COLORS], controlled high contrast, crisp cel-animated edges, intentional negative space. Center the visual around pivot [PIVOT]. Transparent background required; no character, weapon, environment, UI, text, logo, watermark, border, fake checkerboard, or baked shadow. Keep all pixels inside a square canvas and leave safe padding around the edges.

## 2. Layer-only prompt
Create only the [ENERGY CORE / OUTER RIM / MOTION STREAKS / SPARKS / IMPACT RING] layer for the same effect identity. Match palette, line weight, scale and pivot of the hero layer. Isolated transparent background. Do not redraw the hero silhouette or add unrelated elements. No text, logo, watermark, UI, background or fake transparency pattern.

## 3. Frame sequence prompt
Create [N] distinct sequential frames for one original [EFFECT]. Grid: [COLUMNS] columns × [ROWS] rows, equal-sized cells, exact same canvas dimensions per frame. Keep pivot, silhouette identity, scale, camera and palette consistent. Animate only this motion: [DESCRIBE MOTION]. Frame beats: [FRAME 1], [FRAME 2], [FRAME 3] ... [FINAL FRAME]. Each cell contains one complete frame; no gutters, borders, labels, numbering, overlap, crop or motion outside its cell. Transparent background; no characters, scene, text, logo, watermark or fake checkerboard. If exact cell alignment cannot be guaranteed, output individual frames instead of pretending to provide a valid sheet.

## 4. Impact frame prompt
Create one original high-readability anime impact frame: [IMPACT SHAPE]. It must read clearly for a very brief in-game flash and remain legible when reduced to [PIXEL SIZE]. Use [PALETTE], strong silhouette, restrained highlights and no full-screen white flash. Transparent background; no text, logo, watermark, UI or fake checkerboard.

## 5. Consistency repair prompt
Edit the supplied frame so it matches the approved sequence. Preserve exact canvas, pivot, scale, silhouette identity, palette and transparent background. Correct only [SPECIFIC DEFECT]. Do not add details, text, borders, checkerboard, watermark or background. Do not alter neighboring frames.

## 6. Fallback if generation cannot export transparency
Generate on a flat [MAGENTA / GREEN] key background only if local tooling can reliably remove it without damaging edge pixels. Mark the asset as keyed, not transparent. If clean alpha cannot be recovered, rebuild the silhouette with local vector/shape tools or use a Studio-native procedural fallback. Never label a keyed image as alpha-transparent.
