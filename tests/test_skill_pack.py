from __future__ import annotations

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class SkillPackTests(unittest.TestCase):
    def test_every_skill_has_valid_basic_frontmatter(self):
        skill_files = sorted(ROOT.glob("roblox-*/SKILL.md"))
        self.assertGreaterEqual(len(skill_files), 10)
        names = []
        for path in skill_files:
            text = path.read_text(encoding="utf-8")
            self.assertTrue(text.startswith("---\n"), path)
            match = re.search(r"^name:\s*([a-z0-9-]+)\s*$", text, re.MULTILINE)
            desc = re.search(r"^description:\s*>", text, re.MULTILINE)
            self.assertIsNotNone(match, path)
            self.assertIsNotNone(desc, path)
            names.append(match.group(1))
            self.assertIn("AGENT_EXECUTION_CONTRACT.md", text, path)
        self.assertEqual(len(names), len(set(names)))

    def test_new_skills_meet_declared_specialist_quality_sections(self):
        import json
        standards = json.loads((ROOT / "configs/quality-standards.json").read_text(encoding="utf-8"))
        for slug, sections in standards.get("required_specialist_skill_sections", {}).items():
            source = (ROOT / slug / "SKILL.md").read_text(encoding="utf-8")
            for section in sections:
                with self.subTest(skill=slug, section=section):
                    self.assertIn(section, source)

    def test_new_skills_are_registered_in_router_and_research_matrix(self):
        router = (ROOT / "SKILL_ROUTER.md").read_text(encoding="utf-8")
        matrix = (ROOT / "research/SKILL-RESEARCH-MATRIX.md").read_text(encoding="utf-8")
        for slug in ("roblox-npc-ai-engineer", "roblox-procedural-content-engineer", "roblox-camera-systems-engineer", "roblox-vehicle-systems-engineer", "roblox-player-communication-safety-engineer", "roblox-ai-vfx-effect-forge", "roblox-boss-defeat-game-feel", "roblox-chest-reward-reveal", "roblox-bloxbase-trend-intelligence", "roblox-layered-3d-vfx-pipeline", "roblox-procedural-environment-lookdev", "roblox-spellcraft-game-feel", "roblox-dash-game-feel"):
            with self.subTest(skill=slug):
                self.assertIn(slug + "/SKILL.md", router)
                self.assertIn(slug, matrix)

    def test_referenced_skill_files_exist(self):
        required = [
            "roblox-ai-vfx-effect-forge/SKILL.md",
            "roblox-boss-defeat-game-feel/SKILL.md",
            "roblox-boss-defeat-game-feel/templates/boss-defeat-beat-sheet.md",
            "roblox-boss-defeat-game-feel/templates/boss-defeat-test-matrix.md",
            "roblox-chest-reward-reveal/SKILL.md",
            "roblox-chest-reward-reveal/templates/chest-asset-and-rig-checklist.md",
            "roblox-chest-reward-reveal/templates/chest-reveal-sequence.md",
            "roblox-chest-reward-reveal/templates/chest-interaction-test-matrix.md",
            "roblox-bloxbase-trend-intelligence/SKILL.md",
            "roblox-layered-3d-vfx-pipeline/SKILL.md",
            "roblox-procedural-environment-lookdev/SKILL.md",
            "roblox-spellcraft-game-feel/SKILL.md",
            "roblox-dash-game-feel/SKILL.md",
            "scripts/DashPresentationController.luau",
            "templates/PROCEDURAL-ENVIRONMENT-ART-BRIEF.md",
            "templates/ENVIRONMENT-RENDERING-MAPPING-MATRIX.md",
            "templates/FOLIAGE-AND-ENVIRONMENT-LOD-PLAN.md",
            "templates/SPELL-ABILITY-BEAT-SHEET.md",
            "templates/SPELL-HIT-CONTRACT-AND-STATE-MACHINE.md",
            "templates/SPELL-AREA-DENIAL-AND-REACTION-QA.md",
            "templates/DASH-FEEL-TUNING-SHEET.md",
            "templates/DASH-PRESENTATION-MATRIX.md",
            "templates/DASH-MULTIPLAYER-PERFORMANCE-QA.md",
            "integrations/bloxbase/README.md",
            "templates/BLOXBASE-TREND-RESEARCH.md",
            "templates/BLOXBASE-TEMPLATE-AUDIT.md",
            "templates/LAYERED-VFX-LAYER-INVENTORY.md",
            "templates/LAYERED-VFX-IMPORT-CHECKLIST.md",
            "templates/LAYERED-VFX-REVIEW-MATRIX.md",
            "roblox-npc-ai-engineer/SKILL.md",
            "roblox-procedural-content-engineer/SKILL.md",
            "roblox-camera-systems-engineer/SKILL.md",
            "roblox-vehicle-systems-engineer/SKILL.md",
            "roblox-player-communication-safety-engineer/SKILL.md",
            "research/ROBLOX-COMMUNICATION-SAFETY.md",
            "templates/PLAYER-COMMUNICATION-SAFETY-REVIEW.md",
            "research/ROBLOX-VEHICLE-PHYSICS.md",
            "templates/VEHICLE-SYSTEM-DESIGN.md",
            "research/NPC-AI-AND-PATHFINDING.md",
            "research/PROCEDURAL-CONTENT-GENERATION.md",
            "templates/NPC-AI-BEHAVIOR-SPEC.md",
            "templates/PROCEDURAL-CONTENT-GENERATION-SPEC.md",
            "templates/CAMERA-CONTROLLER-SPEC.md",
            "templates/VEHICLE-SYSTEM-DESIGN.md",
            "docs/SKILL-QUALITY-AND-RESEARCH-STANDARD.md",
            "roblox-game-polish/SKILL.md",
            "roblox-growth-intelligence-agent/SKILL.md",
            "roblox-growth-intelligence-agent/docs/BUILD-IMPLEMENTATION-HANDOFF.md",
            "roblox-growth-intelligence-agent/docs/PROGRESSION-LOOP-PLAYBOOK.md",
            "roblox-growth-intelligence-agent/workflows/GROWTH-OPERATOR-RUNBOOK.md",
            "roblox-growth-intelligence-agent/tools/game_intelligence/collector.py",
            "roblox-growth-intelligence-agent/tools/progression_intelligence/economy.py",
            "roblox-growth-intelligence-agent/templates/game-audit.md",
            "roblox-growth-intelligence-agent/templates/experiment-log.csv",
            "roblox-progression-builder/SKILL.md",
            "roblox-gameplay-systems/SKILL.md",
            "roblox-detailed-modeling/SKILL.md",
            "roblox-blender-creature/SKILL.md",
            "roblox-blender-creature/README.md",
            "roblox-blender-creature/LICENSE",
            "roblox-blender-creature/scripts/hy3d_shape.py",
            "roblox-blender-creature/scripts/blender_cleanup.py",
            "roblox-blender-creature/scripts/export_roblox_fbx.py",
            "roblox-blender-creature/scripts/roblox_studs.luau",
            "roblox-blender-creature/assets/studs_overlay.png",
            "roblox-cartoon-ui/SKILL.md",
            "roblox-custom-vfx/SKILL.md",
            "roblox-custom-vfx/assets/README.md",
            "roblox-custom-vfx/assets/VFXService.luau",
            "roblox-custom-vfx/assets/VFXServerBootstrap.server.luau",
            "roblox-custom-vfx/assets/VFXController.luau",
            "roblox-custom-vfx/assets/VFXClient.client.luau",
            "roblox-detailed-modeling/assets/README.md",
            "roblox-detailed-modeling/assets/blender_katana_generator.py",
            "roblox-detailed-modeling/assets/blender_export_fbx.py",
            "roblox-detailed-modeling/assets/verify_model.luau",
            "roblox-quality-fiver/assets/README.md",
            "roblox-quality-fiver/assets/audit_and_fix.luau",
            "roblox-quality-fiver/assets/elevate_environment.luau",
            "roblox-quality-fiver/assets/InteractiveGuide.luau",
            "roblox-growth-intelligence-agent/playbooks/DISCOVERY-PACKAGING-PLAYBOOK.md",
            "roblox-growth-intelligence-agent/playbooks/FIRST-SESSION-ACTIVATION-PLAYBOOK.md",
            "roblox-growth-intelligence-agent/playbooks/RETENTION-PROGRESSION-PLAYBOOK.md",
            "roblox-growth-intelligence-agent/playbooks/FAIR-MONETIZATION-PLAYBOOK.md",
            "roblox-quality-fiver/SKILL.md",
            "roblox-animation-rig/SKILL.md",
            "AGENT_EXECUTION_CONTRACT.md",
            "references/ROBLOX-GROWTH-INTEGRATION.md",
            "scripts/verify_model.luau",
            "scripts/audit_and_fix.luau",
            "scripts/elevate_environment.luau",
            "scripts/InteractiveGuide.luau",
            "scripts/audit_ui.luau",
            "scripts/CartoonUIFactory.luau",
            "scripts/build_aaa_player_hud.luau",
            "scripts/HUDController.client.luau",
            "scripts/build_shop_ui_template.luau",
            "scripts/VFXService.luau",
            "scripts/VFXServerBootstrap.server.luau",
            "scripts/VFXController.luau",
            "scripts/VFXClient.client.luau",
            "scripts/CutscenePlayer.luau",
            "scripts/blender_chest_rig_anim.py",
            "scripts/stress_test_anim.luau",
            "scripts/build_keyframe_sequence.luau",
            "scripts/blender_katana_generator.py",
            "scripts/blender_export_fbx.py",
            "scripts/blender_rig_export.py",
            "references/blender-and-studio-pipeline.md",
            "references/cartoon-ui-components.md",
            "references/vfx-recipes-and-budgets.md",
            "references/audit-playbooks.md",
            "references/rigging-and-retargeting.md",
        ]
        for relative in required:
            with self.subTest(path=relative):
                self.assertTrue((ROOT / relative).is_file(), relative)


    def test_skill_local_assets_match_canonical_shared_templates(self):
        pairs = [
            ("roblox-custom-vfx/assets/VFXService.luau", "scripts/VFXService.luau"),
            ("roblox-custom-vfx/assets/VFXServerBootstrap.server.luau", "scripts/VFXServerBootstrap.server.luau"),
            ("roblox-custom-vfx/assets/VFXController.luau", "scripts/VFXController.luau"),
            ("roblox-custom-vfx/assets/VFXClient.client.luau", "scripts/VFXClient.client.luau"),
            ("roblox-detailed-modeling/assets/blender_katana_generator.py", "scripts/blender_katana_generator.py"),
            ("roblox-detailed-modeling/assets/blender_export_fbx.py", "scripts/blender_export_fbx.py"),
            ("roblox-detailed-modeling/assets/verify_model.luau", "scripts/verify_model.luau"),
            ("roblox-quality-fiver/assets/audit_and_fix.luau", "scripts/audit_and_fix.luau"),
            ("roblox-quality-fiver/assets/elevate_environment.luau", "scripts/elevate_environment.luau"),
            ("roblox-quality-fiver/assets/InteractiveGuide.luau", "scripts/InteractiveGuide.luau"),
        ]
        for bundled, canonical in pairs:
            with self.subTest(asset=bundled):
                self.assertEqual((ROOT / bundled).read_bytes(), (ROOT / canonical).read_bytes())

    def test_growth_agent_registers_all_four_focused_playbooks(self):
        growth = (ROOT / "roblox-growth-intelligence-agent/SKILL.md").read_text(encoding="utf-8")
        names = [
            "DISCOVERY-PACKAGING-PLAYBOOK.md",
            "FIRST-SESSION-ACTIVATION-PLAYBOOK.md",
            "RETENTION-PROGRESSION-PLAYBOOK.md",
            "FAIR-MONETIZATION-PLAYBOOK.md",
        ]
        for name in names:
            with self.subTest(playbook=name):
                self.assertIn(f"playbooks/{name}", growth)
                self.assertTrue((ROOT / "roblox-growth-intelligence-agent/playbooks" / name).is_file())

    def test_growth_skill_routes_to_local_builder(self):
        growth = (ROOT / "roblox-growth-intelligence-agent/SKILL.md").read_text(encoding="utf-8")
        builder = (ROOT / "roblox-game-builder/SKILL.md").read_text(encoding="utf-8")
        self.assertIn("../roblox-game-builder/SKILL.md", growth)
        self.assertIn("../roblox-growth-intelligence-agent/SKILL.md", builder)
        self.assertNotIn("github.com/NexusDigitalStudioPK/roblox-growth-intelligence-agent", growth)

    def test_game_polish_is_routed_from_builder_and_reel_skill(self):
        builder = (ROOT / "roblox-game-builder/SKILL.md").read_text(encoding="utf-8")
        reel = (ROOT / "roblox-reel-playbooks/SKILL.md").read_text(encoding="utf-8")
        polish = (ROOT / "roblox-game-polish/SKILL.md").read_text(encoding="utf-8")
        self.assertIn("../roblox-game-polish/SKILL.md", builder)
        self.assertIn("../roblox-game-polish/SKILL.md", reel)
        self.assertIn("Evidence boundary for the source Reel", polish)
        self.assertIn("AGENT_EXECUTION_CONTRACT.md", polish)

    def test_mutating_templates_default_to_safe_mode(self):
        environment = (ROOT / "scripts/elevate_environment.luau").read_text(encoding="utf-8")
        hud = (ROOT / "scripts/build_aaa_player_hud.luau").read_text(encoding="utf-8")
        shop = (ROOT / "scripts/build_shop_ui_template.luau").read_text(encoding="utf-8")
        audit = (ROOT / "scripts/audit_and_fix.luau").read_text(encoding="utf-8")
        self.assertIn("local APPLY_PRESET = false", environment)
        self.assertIn("local CONFIRM_GLOBAL_LIGHTING_CHANGE = false", environment)
        self.assertIn("local APPLY_CHANGES = false", hud)
        self.assertIn("local APPLY_CHANGES = false", shop)
        self.assertNotIn(".Anchored =", audit)
        self.assertNotIn(":Destroy()", audit)

    def test_builder_does_not_assign_localscript_source_at_runtime(self):
        for path in (ROOT / "scripts").glob("*.luau"):
            text = path.read_text(encoding="utf-8")
            self.assertNotRegex(text, r"\bLocalScript\s*\.\s*Source\s*=")

    def test_vfx_is_allowlisted_and_client_is_not_authoritative(self):
        service = (ROOT / "scripts/VFXService.luau").read_text(encoding="utf-8")
        bridge = (ROOT / "scripts/VFXClient.client.luau").read_text(encoding="utf-8")
        self.assertIn("local ALLOWED", service)
        self.assertIn("ALLOWED[effectId] == true", service)
        self.assertIn("local allowed", bridge)
        self.assertNotIn("FireServer", bridge)
        self.assertIn("VFXService.Init()", (ROOT / "scripts/VFXServerBootstrap.server.luau").read_text(encoding="utf-8"))
        self.assertIn("GuiService.ReducedMotionEnabled", (ROOT / "scripts/VFXController.luau").read_text(encoding="utf-8"))

    def test_cutscene_has_restore_and_cleanup_guards(self):
        text = (ROOT / "scripts/CutscenePlayer.luau").read_text(encoding="utf-8")
        self.assertIn("previousType = camera.CameraType", text)
        self.assertIn("workspace.CurrentCamera.CameraType = previousType", text)
        self.assertNotIn("CameraSubject =", text)
        self.assertIn("previousJumpHeight", text)
        self.assertIn("xpcall", text)
        self.assertIn("local function cleanup()", text)

    def test_blender_generators_are_non_destructive_by_default(self):
        katana = (ROOT / "scripts/blender_katana_generator.py").read_text(encoding="utf-8")
        chest = (ROOT / "scripts/blender_chest_rig_anim.py").read_text(encoding="utf-8")
        for source in (katana, chest):
            self.assertNotIn("bpy.ops.object.delete", source)
            self.assertNotIn("clear_scene", source.lower())
            self.assertNotIn("bpy.ops.export_scene.fbx", source)

    def test_blender_creature_pipeline_is_optional_and_safe(self):
        skill = (ROOT / "roblox-blender-creature/SKILL.md").read_text(encoding="utf-8")
        builder = (ROOT / "roblox-game-builder/SKILL.md").read_text(encoding="utf-8")
        shape = (ROOT / "roblox-blender-creature/scripts/hy3d_shape.py").read_text(encoding="utf-8")
        export = (ROOT / "roblox-blender-creature/scripts/export_roblox_fbx.py").read_text(encoding="utf-8")
        studs = (ROOT / "roblox-blender-creature/scripts/roblox_studs.luau").read_text(encoding="utf-8")
        self.assertIn("../AGENT_EXECUTION_CONTRACT.md", skill)
        self.assertIn("OPTIONAL, not a requirement", skill)
        self.assertIn("8 GB", skill)
        self.assertIn("../roblox-blender-creature/SKILL.md", builder)
        self.assertIn("local_files_only", shape)
        self.assertIn("ALLOW_OVERWRITE", export)
        self.assertIn("local APPLY_CHANGES = false", studs)

    def test_viewport_preview_does_not_clear_user_content(self):
        source = (ROOT / "scripts/CartoonUIFactory.luau").read_text(encoding="utf-8")
        self.assertNotIn("ClearAllChildren", source)
        self.assertIn("CreatedByRobloxSkillUIFactory", source)
        self.assertIn("function Factory.createWindow", source)
        self.assertIn("function Factory.createCapButton", source)


if __name__ == "__main__":
    unittest.main()
