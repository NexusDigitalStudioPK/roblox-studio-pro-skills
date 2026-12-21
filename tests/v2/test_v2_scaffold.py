from __future__ import annotations

import csv
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
NEW_SKILLS = [
    "roblox-security-engineer",
    "roblox-automated-qa",
    "roblox-player-analytics",
    "roblox-monetization-engineer",
    "roblox-world-architect",
    "roblox-performance-engineer",
    "roblox-liveops-manager",
    "roblox-audio-cinematic-director",
]


class V2ScaffoldTests(unittest.TestCase):
    def test_all_v2_skills_have_manifest_and_workflow(self) -> None:
        for skill in NEW_SKILLS:
            with self.subTest(skill=skill):
                path = ROOT / skill / "SKILL.md"
                self.assertTrue(path.is_file(), f"missing {path}")
                content = path.read_text(encoding="utf-8")
                self.assertTrue(content.startswith("---\n"))
                frontmatter = content.split("---", 2)[1]
                self.assertIn("name:", frontmatter)
                self.assertIn("description:", frontmatter)
                self.assertIn("## Mission", content)
                self.assertIn("## Workflow", content)

    def test_router_references_all_v2_skills(self) -> None:
        router = (ROOT / "SKILL_ROUTER.md").read_text(encoding="utf-8")
        for skill in NEW_SKILLS:
            with self.subTest(skill=skill):
                self.assertIn(f"{skill}/SKILL.md", router)

    def test_configs_are_valid_and_zero_budget_by_default(self) -> None:
        zero = json.loads((ROOT / "configs/zero-budget.json").read_text(encoding="utf-8"))
        default = json.loads((ROOT / "configs/default-game-config.json").read_text(encoding="utf-8"))
        standards = json.loads((ROOT / "configs/quality-standards.json").read_text(encoding="utf-8"))
        self.assertEqual(zero["currency_budget_usd"], 0)
        self.assertEqual(zero["robux_budget"], 0)
        self.assertFalse(zero["allow_paid_assets"])
        self.assertFalse(zero["allow_paid_plugins"])
        self.assertTrue(default["defaults"]["publishing_requires_approval"])
        self.assertEqual(set(NEW_SKILLS), set(standards["required_new_v2_skills"]))

    def test_creator_reference_skills_have_templates_and_dash_helper(self) -> None:
        skill_files = {
            "roblox-procedural-environment-lookdev": [
                "PROCEDURAL-ENVIRONMENT-ART-BRIEF.md",
                "ENVIRONMENT-RENDERING-MAPPING-MATRIX.md",
                "FOLIAGE-AND-ENVIRONMENT-LOD-PLAN.md",
            ],
            "roblox-spellcraft-game-feel": [
                "SPELL-ABILITY-BEAT-SHEET.md",
                "SPELL-HIT-CONTRACT-AND-STATE-MACHINE.md",
                "SPELL-AREA-DENIAL-AND-REACTION-QA.md",
            ],
            "roblox-dash-game-feel": [
                "DASH-FEEL-TUNING-SHEET.md",
                "DASH-PRESENTATION-MATRIX.md",
                "DASH-MULTIPLAYER-PERFORMANCE-QA.md",
            ],
        }
        for skill, templates in skill_files.items():
            content = (ROOT / skill / "SKILL.md").read_text(encoding="utf-8")
            self.assertIn("## Mission", content)
            self.assertIn("## Workflow", content)
            for template in templates:
                with self.subTest(skill=skill, template=template):
                    self.assertTrue((ROOT / "templates" / template).is_file())
        helper = (ROOT / "scripts/DashPresentationController.luau").read_text(encoding="utf-8")
        self.assertIn("MAX_SNAPSHOTS = 4", helper)
        self.assertNotIn("HumanoidRootPart.CFrame =", helper)
        self.assertNotIn("AssemblyLinearVelocity =", helper)

    def test_demo_is_a_strict_rojo_project_and_evals_are_present(self) -> None:
        project = json.loads((ROOT / "examples/territory-demo/default.project.json").read_text(encoding="utf-8"))
        self.assertEqual(project["name"], "RobloxStudioProV2TerritoryDemo")
        server = (ROOT / "examples/territory-demo/src/ServerScriptService/TerritoryCapture.server.luau").read_text(encoding="utf-8")
        client = (ROOT / "examples/territory-demo/src/StarterPlayer/StarterPlayerScripts/TerritoryCapture.client.luau").read_text(encoding="utf-8")
        self.assertTrue(server.startswith("--!strict"))
        self.assertTrue(client.startswith("--!strict"))
        self.assertIn("HumanoidRootPart", server)
        self.assertNotIn("clientPosition", server)
        evals = json.loads((ROOT / "tests/evals/skill-routing.json").read_text(encoding="utf-8"))
        self.assertGreaterEqual(len(evals["cases"]), 5)

    def test_shared_memory_does_not_claim_live_game_was_inspected(self) -> None:
        state = (ROOT / "PROJECT_STATE.md").read_text(encoding="utf-8")
        self.assertIn("NOT YET INSPECTED", state)
        self.assertIn("UNKNOWN", state)

    def test_root_agent_rules_preserve_approval_boundaries(self) -> None:
        rules = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
        self.assertIn("$0 and 0 Robux", rules)
        self.assertIn("Never publish", rules)
        self.assertIn("not the same as a live Roblox Studio change", rules)


    def test_new_specialist_skills_have_operational_depth_and_templates(self) -> None:
        template_map = {
            "roblox-security-engineer": "SECURITY-THREAT-MODEL.md",
            "roblox-automated-qa": "QA-TEST-PLAN.md",
            "roblox-performance-engineer": "PERFORMANCE-BASELINE.md",
            "roblox-player-analytics": "ANALYTICS-METRIC-DICTIONARY.csv",
            "roblox-inventory-systems-engineer": "INVENTORY-ITEM-SCHEMA.md",
            "roblox-quest-systems-designer": "QUEST-STATE-MACHINE.md",
            "roblox-progression-builder": "PROGRESSION-DESIGN.md",
            "roblox-monetization-engineer": "MONETIZATION-REVIEW.md",
            "roblox-world-architect": "WORLD-DESIGN-REVIEW.md",
            "roblox-liveops-manager": "LIVEOPS-RUNBOOK.md",
            "roblox-audio-cinematic-director": "AUDIO-CINEMATIC-CUE-SHEET.csv",
            "roblox-npc-ai-engineer": "NPC-AI-BEHAVIOR-SPEC.md",
            "roblox-procedural-content-engineer": "PROCEDURAL-CONTENT-GENERATION-SPEC.md",
            "roblox-camera-systems-engineer": "CAMERA-CONTROLLER-SPEC.md",
            "roblox-vehicle-systems-engineer": "VEHICLE-SYSTEM-DESIGN.md",
            "roblox-player-communication-safety-engineer": "PLAYER-COMMUNICATION-SAFETY-REVIEW.md",
            "roblox-ui-motion-designer": "UI-MOTION-SPEC.md",
            "roblox-sprite-art-director": "SPRITESHEET-TECH-SPEC.md",
            "roblox-environment-lighting-artist": "ENVIRONMENT-LIGHTING-BRIEF.md",
            "roblox-sfx-designer": "SFX-MIX-PLAN.md",
            "roblox-economy-balancer": "ECONOMY-SIMULATION-WORKSHEET.md",
            "roblox-build-release-engineer": "BUILD-RELEASE-CHECKLIST.md",
        }
        required_phrases = {
            "roblox-security-engineer": ["server derives", "rate limit", "idempotent", "replay"],
            "roblox-automated-qa": ["StudioTestService", "Plugin", "BLOCKED", "NOT RUN"],
            "roblox-performance-engineer": ["MicroProfiler", "frame time", "same device", "before/after"],
            "roblox-player-analytics": ["published", "24 hours", "correlation", "discovery algorithm"],
            "roblox-monetization-engineer": ["ProcessReceipt", "PurchaseId", "ArePaidRandomItemsRestricted", "IsPaidItemTradingAllowed"],
            "roblox-world-architect": ["block out", "spawn", "sightline", "streaming"],
            "roblox-liveops-manager": ["Unix timestamps", "idempotent", "rejoin", "rollback"],
            "roblox-audio-cinematic-director": ["AudioPlayer", "AudioEmitter", "Wire", "SoundGroup"],
            "roblox-npc-ai-engineer": ["PathfindingService", "Path.Blocked", "server-owned", "streaming", "blocked waypoint"],
            "roblox-procedural-content-engineer": ["seed", "fallback", "quality", "diversity", "controllability", "targetContainer"],
            "roblox-camera-systems-engineer": ["CurrentCamera", "Scriptable", "PreferredInput", "restore", "reduced-motion"],
            "roblox-vehicle-systems-engineer": ["VehicleSeat", "SteerFloat", "network ownership", "server", "HingeConstraint"],
            "roblox-player-communication-safety-engineer": ["TextChatService", "under 60 seconds", "GetNonChatStringForBroadcastAsync", "fail closed", "SetDirectChatRequester"],
            "roblox-ui-motion-designer": ["ReducedMotionEnabled", "CoreUISafeInsets", "single owner", "canonical target state", "ScreenInsets"],
            "roblox-sprite-art-director": ["FlipbookLayout", "OneShot", "FlipbookFramerate", "Lifetime", "exact multiples"],
            "roblox-environment-lighting-artist": ["Atmosphere Density", "BloomEffect", "ColorCorrectionEffect", "graphics quality", "sightline"],
            "roblox-sfx-designer": ["AudioDeviceOutput.Player", "AudioEmitter", "AudioListener", "DistanceAttenuation", "asset privacy", "Wire"],
            "roblox-economy-balancer": ["Net issuance", "Time-to-afford", "fixed random seed", "holdout", "sensitivity", "cohort", "purchased"],
            "roblox-build-release-engineer": ["pull_request_target", "full-length commit SHA", "protected GitHub Environment", "artifact checksum", "Rojo", "untrusted PR"],
            "roblox-monetization-engineer": ["PurchaseId", "two servers at the same time", "NotProcessedYet", "non-deterministic order", "unresolved"],
            "roblox-player-analytics": ["funnelSessionId", "100 unique custom event names", "up to three custom fields", "minimum detectable effect", "14–60 days", "staged"],
            "roblox-liveops-manager": ["ConfigService:GetConfigAsync", "GetConfigForPlayerAsync", "staged config", "EventId", "OperationId", "known-good prior configuration"],
            "roblox-inventory-systems-engineer": ["server-owned OperationId", "durable transaction journal", "cross-player trade protocol", "conservation rule", "cannot be assumed atomic"],
            "roblox-quest-systems-designer": ["stable EventId", "claim OperationId", "UTC period IDs", "durable transaction", "catalog migration"],
            "roblox-progression-builder": ["Shared transaction ownership", "server-generated EventId", "stable OperationId", "duplicate reward handlers"],
        }
        for skill, template in template_map.items():
            with self.subTest(skill=skill):
                content = (ROOT / skill / "SKILL.md").read_text(encoding="utf-8")
                lowered = content.lower()
                self.assertIn("## Workflow", content)
                self.assertIn("## Research and platform baseline", content)
                self.assertIn("../research/README.md", content)
                self.assertIn(f"../templates/{template}", content)
                self.assertTrue((ROOT / "templates" / template).is_file())
                for phrase in required_phrases[skill]:
                    self.assertIn(phrase.lower(), lowered, f"{skill} missing {phrase}")

    def test_specialist_templates_are_indexed_and_csv_schema_is_valid(self) -> None:
        index = (ROOT / "templates/README.md").read_text(encoding="utf-8")
        names = [
            "SECURITY-THREAT-MODEL.md",
            "QA-TEST-PLAN.md",
            "PERFORMANCE-BASELINE.md",
            "ANALYTICS-METRIC-DICTIONARY.csv",
            "MONETIZATION-REVIEW.md",
            "WORLD-DESIGN-REVIEW.md",
            "LIVEOPS-RUNBOOK.md",
            "AUDIO-CINEMATIC-CUE-SHEET.csv",
            "INVENTORY-ITEM-SCHEMA.md",
            "QUEST-STATE-MACHINE.md",
            "PROGRESSION-DESIGN.md",
            "NPC-AI-BEHAVIOR-SPEC.md",
            "PROCEDURAL-CONTENT-GENERATION-SPEC.md",
            "CAMERA-CONTROLLER-SPEC.md",
            "VEHICLE-SYSTEM-DESIGN.md",
            "PLAYER-COMMUNICATION-SAFETY-REVIEW.md",
            "UI-MOTION-SPEC.md",
            "SPRITESHEET-TECH-SPEC.md",
            "ENVIRONMENT-LIGHTING-BRIEF.md",
            "SFX-MIX-PLAN.md",
            "ECONOMY-SIMULATION-WORKSHEET.md",
            "BUILD-RELEASE-CHECKLIST.md",
        ]
        for name in names:
            with self.subTest(template=name):
                self.assertIn(name, index)
                self.assertGreater((ROOT / "templates" / name).stat().st_size, 100)
        for name in ["ANALYTICS-METRIC-DICTIONARY.csv", "AUDIO-CINEMATIC-CUE-SHEET.csv"]:
            with self.subTest(csv_template=name):
                rows = list(csv.reader((ROOT / "templates" / name).open(encoding="utf-8", newline="")))
                self.assertGreaterEqual(len(rows), 2)
                self.assertEqual(len(rows[0]), len(set(rows[0])))
                self.assertTrue(all(field.strip() for field in rows[0]))
                self.assertEqual(len(rows[0]), len(rows[1]))

    def test_router_loads_qa_for_substantive_implementation_and_relevant_risk(self) -> None:
        router = (ROOT / "SKILL_ROUTER.md").read_text(encoding="utf-8").lower()
        self.assertIn("nontrivial", router)
        self.assertIn("automated qa", router)
        self.assertIn("persistence", router)
        self.assertIn("multiplayer", router)
        self.assertIn("purchase", router)


    def test_skill_registry_is_the_bloxbot_source_of_truth(self) -> None:
        catalog = json.loads((ROOT / "configs/skill-catalog.json").read_text(encoding="utf-8"))
        packs = json.loads((ROOT / "configs/skill-packs.json").read_text(encoding="utf-8"))
        bot = (ROOT / "roblox-growth-intelligence-agent/BLOXBOT-INSTRUCTIONS.md").read_text(encoding="utf-8")
        orchestrator = (ROOT / "roblox-pro-developer/SKILL.md").read_text(encoding="utf-8")
        integration = (ROOT / "docs/BLOXBOT-INTEGRATION.md").read_text(encoding="utf-8")
        self.assertEqual(63, len(catalog["skills"]))
        self.assertEqual(31, len(packs["packs"]))
        self.assertEqual(
            set(packs["baseline_skills"]),
            set(catalog["core_skills"]),
        )
        self.assertIn("63-skill system", bot)
        self.assertIn("roblox-pro-developer/SKILL.md", bot)
        self.assertIn("configs/skill-catalog.json", bot)
        self.assertIn("nontrivial implementation", orchestrator.lower())
        self.assertIn("docs/BLOXBOT-INTEGRATION.md", (ROOT / "README.md").read_text(encoding="utf-8"))
        self.assertIn("write-capable", integration)
        self.assertIn("does not establish a Roblox Studio connection", integration)

    def test_creator_preferences_and_token_efficiency_are_documented(self) -> None:
        preferences = (ROOT / "CREATOR_PREFERENCES.md").read_text(encoding="utf-8")
        memory = (ROOT / "core/memory/creator-preferences.md").read_text(encoding="utf-8")
        contract = (ROOT / "AGENT_EXECUTION_CONTRACT.md").read_text(encoding="utf-8")
        self.assertIn("$0 and 0 Robux", preferences)
        self.assertIn("confirmed", memory.lower())
        self.assertIn("token efficiency", contract.lower())
        self.assertIn("code-golf", contract.lower())

    def test_physics_terrain_window_and_research_assets_are_wired(self) -> None:
        packs = json.loads((ROOT / "configs/skill-packs.json").read_text(encoding="utf-8"))
        self.assertIn("physics-and-3d-world", {pack["id"] for pack in packs["packs"]})
        for name in ["PHYSICS-SYSTEM-DESIGN.md", "UI-WINDOW-SYSTEM-SPEC.md", "CREATOR-PREFERENCES.md"]:
            self.assertTrue((ROOT / "templates" / name).is_file(), name)
            self.assertIn(name, (ROOT / "templates/README.md").read_text(encoding="utf-8"))
        research = (ROOT / "research/PHYSICS-TERRAIN-3D-WORLD.md").read_text(encoding="utf-8")
        networking = (ROOT / "roblox-networking-engineer/SKILL.md").read_text(encoding="utf-8")
        self.assertIn("Jolt", research)
        self.assertIn("not a Roblox runtime", networking)
        self.assertIn("Terrain", research)
        self.assertTrue((ROOT / "scripts/UIWindowManager.luau").is_file())

if __name__ == "__main__":
    unittest.main()


    def test_bloxbase_and_layered_vfx_specialists_are_operational_and_registered(self) -> None:
        catalog = json.loads((ROOT / "configs/skill-catalog.json").read_text(encoding="utf-8"))
        packs = json.loads((ROOT / "configs/skill-packs.json").read_text(encoding="utf-8"))
        router = (ROOT / "SKILL_ROUTER.md").read_text(encoding="utf-8")
        self.assertEqual(60, len(catalog["skills"]))
        self.assertEqual(28, len(packs["packs"]))
        for slug, sections, templates in [
            ("roblox-bloxbase-trend-intelligence",
             ["## Data boundaries and trust model", "## BloxBase research workflow", "## Integration contract", "## Acceptance"],
             ["BLOXBASE-TREND-RESEARCH.md", "BLOXBASE-TEMPLATE-AUDIT.md"]),
            ("roblox-layered-3d-vfx-pipeline",
             ["## Layer extraction and reconstruction", "## Roblox runtime and gameplay integration", "## Multi-angle visual review", "## Performance and acceptance gates"],
             ["LAYERED-VFX-LAYER-INVENTORY.md", "LAYERED-VFX-IMPORT-CHECKLIST.md", "LAYERED-VFX-REVIEW-MATRIX.md"]),
        ]:
            content = (ROOT / slug / "SKILL.md").read_text(encoding="utf-8")
            for section in sections:
                self.assertIn(section, content)
            for template in templates:
                self.assertGreater((ROOT / "templates" / template).stat().st_size, 100)
                self.assertIn(template, (ROOT / "templates/README.md").read_text(encoding="utf-8"))
            self.assertIn(f"{slug}/SKILL.md", router)
        bloxbase = (ROOT / "integrations/bloxbase/README.md").read_text(encoding="utf-8")
        self.assertIn("do not document a supported developer API", bloxbase)
        self.assertIn("read-only", bloxbase.lower())
        self.assertIn("free templates", bloxbase.lower())
