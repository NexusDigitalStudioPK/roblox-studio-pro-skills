# Before You Build: Five Practical Roblox Development Decisions

## Source limitation
The Reel's caption says "5 things to know before you make a Roblox game", but its full video transcript was not accessible. The checklist below is a practical agent framework, not a claimed transcript of the creator's five points.

## Five decisions before production

### 1. Define the player fantasy and audience
Write one sentence describing who the game is for, what players repeatedly do, and why that is appealing. Identify the intended device mix and session context. Avoid starting from a genre label alone.

### 2. Prove the core loop before expanding scope
Map: player action → challenge/decision → readable feedback → meaningful payoff → next motivation. Prototype the smallest playable version of that loop. Do not build a large map, shop, rebirth system or content catalog before the core loop is fun.

### 3. Choose a differentiator players can actually experience
Compare a small set of games serving the same player intent. Identify one meaningful difference in mechanics, social play, theme, mastery or player expression. A renamed clone or cosmetic reskin is not a differentiator.

### 4. Scope for the actual team, device and budget
List must-have, later and explicitly out-of-scope features. Plan around the developer's available time, current skill and target hardware. For a $0 project, prioritize Studio-native tools, existing assets and free local workflows. Avoid paid dependencies and unnecessary plugin reliance.

### 5. Design measurement and testing into the first prototype
Define a few milestones before adding analytics: time to first meaningful action, first successful loop, tutorial completion, session exit point, and device/platform. Use Roblox's current Creator Analytics and Funnel events where appropriate. Playtest with fresh users and actual target devices; do not assume the developer understands the controls because they built the game.

## Agent execution checklist
- Inspect existing project before creating files or replacing systems.
- Write a one-page concept and core-loop diagram.
- Build a vertical slice: spawn → core action → challenge → reward → repeat.
- Validate controls, performance, UI scale and readability on mobile, desktop and gamepad as relevant.
- Verify server authority for rewards, currency, damage, inventory and progression.
- Add only the next necessary system after the loop is validated.
- Keep a change log, test report and rollback notes.
- Never promise a launch date, player count or growth outcome without evidence.

## Done when
A small playable prototype demonstrates the intended loop, target devices are identified, a real differentiator is testable, and the next development milestone is evidence-based.
