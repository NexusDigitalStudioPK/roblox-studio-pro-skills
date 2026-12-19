# Free Roblox UI Workflow & Plugin Evaluation

## Purpose
Create responsive, consistent Roblox UI using built-in Studio components and optional genuinely free Creator Store tools. The Reel mentions UI Generator, AutoScale Lite and Icon Library PRO. Its caption identifies the UI Generator and Icon Library PRO as paid ($4.99 each); they are excluded from this $0 workflow.

## Free options found in the Creator Store (verify current listing before use)
- **AutoScale Lite by ZacBytes** — Creator Store listing: https://create.roblox.com/store/asset/1496745047/AutoScale-Lite . The listing describes converting GUI size/position between Scale and Offset and adding UIAspectRatioConstraint. Read the author's documentation and test output. Do not assume it perfectly handles localization, dynamic text or every layout.
- **UI SUITE LITE** — Creator Store listing: https://create.roblox.com/store/asset/11362933786/UI-SUITE-LITE-UI-Design-Tools . Its listing describes a free lightweight version with auto-scaler, scale/offset conversion, anchor-point and basic responsive UI tools. Review permissions, source behavior and recent reviews before installing.
- **Built-in Roblox UI** — use ScreenGui, Frame, TextLabel, TextButton, UIListLayout, UIGridLayout, UIPadding, UIAspectRatioConstraint, UIScale, UIStroke and UI constraints directly. This is the default; no plugin required.

## Plugin safety checklist
Before installing or running any plugin:
1. Verify the exact Creator Store publisher, asset page, current price and recent update/reviews.
2. Read documentation and inspect any available source/permissions.
3. Duplicate the place or save a version checkpoint.
4. Test on a throwaway copy and inspect every inserted/modified instance and script.
5. Do not grant credentials, tokens or unrelated permissions.
6. Remove it if it injects obfuscated code, unexpected remotes, external requests, scripts unrelated to UI or unexplained changes.
7. Never assume a plugin is free because a Reel says so; the live Creator Store listing is authoritative.

## Responsive UI standards
- Prefer Scale for proportional positioning/sizing where appropriate; use Offset for fixed padding, borders and small details.
- Use AnchorPoint intentionally; don't apply a global conversion blindly.
- Use UIListLayout/UIGridLayout for collections instead of manually positioning every item.
- Use UIAspectRatioConstraint only where preserving a fixed ratio is actually desired.
- Use AutomaticSize and text wrapping deliberately; test long labels and localization expansion.
- Support safe areas, notches, different aspect ratios, touch targets and gamepad focus.
- Test at minimum small phone, large phone/tablet, desktop widescreen and gamepad/console layouts as relevant.
- Check scrolling, modal layering, text clipping, button states, selection/focus, contrast and accessibility.

## Agent implementation protocol
1. Audit the current UI tree and identify reusable components/theme conventions.
2. Create a responsive UI spec before editing.
3. Prefer built-in layout objects and existing project components.
4. If a plugin is requested, confirm it is currently free and owner-approved; do not install automatically.
5. Implement the smallest scoped changes and preserve existing UI behavior.
6. Test all target viewport/device sizes and inspect the hierarchy for unexpected plugin changes.
7. Report plugin names/links, verified current price, what it changed and test results.

## $0 rule
Never use the paid UI Generator or Icon Library PRO described in the Reel. Do not substitute another paid icon pack. Create simple icons with built-in UI shapes or use assets the owner already has rights to use.
