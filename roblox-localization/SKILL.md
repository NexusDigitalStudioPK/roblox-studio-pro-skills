---
name: roblox-localization
description: >
  Localizes Roblox UI and gameplay text, manages source strings and translations, and validates
  locale-specific layouts. Use when adding text, translation, dynamic strings or locale support.
---

# Roblox Localization

Read `../AGENT_EXECUTION_CONTRACT.md` and inspect the current LocalizationTable, source locale, UI layout and text ownership before changing strings.

## Build a maintainable string system

- Treat localization as a product pipeline: inventory player-facing text, assign stable keys/context, select a source locale, capture strings, obtain human review, import translations and verify them in Studio.
- Keep gameplay logic separate from display strings. Use key-based lookup for dynamic text and localization parameters for variable values; never concatenate translated sentence fragments.
- Provide translators context, screenshots/examples and intended tone. Preserve placeholders, formatting tokens, plural/number meaning, item IDs and gameplay terminology. Do not mark unreviewed machine output as approved copy.
- LocalizationTables are resources, not runtime mutable databases. Update them through the supported content workflow instead of rewriting the entire table during play.
- Design UI for expansion: wrapping, AutomaticSize/constraints, right-to-left considerations where relevant, long strings, fonts/glyph coverage, controller navigation and small screens.

## Player-authored text boundary

Captured game UI text and player-entered text have different rules. Never add player text to a translation table or translate it as a substitute for moderation. Conversation uses `TextChatService`; other player-authored text follows filtering and rate-limit requirements in `../roblox-player-communications/SKILL.md`. Preserve usernames/IDs and protected tokens unless product policy explicitly provides a safe display transform.

## Validate

For each supported locale, inspect menus, HUD, shops, quests, errors and dynamic messages with short and long values. Test missing translation fallback, placeholder integrity, number/date/currency formatting, truncation, clipping, overlap, text scaling and glyph rendering. Check RTL behavior when that locale is supported. Verify source changes do not silently invalidate translation keys or produce ambiguous duplicate sources.

## Peer skills

- `../roblox-player-communications/SKILL.md` — chat, signs, pet names and moderation boundaries.
- `../roblox-cartoon-ui/SKILL.md` — UI layout, automatic sizing, wrapping and text scaling.
- `../roblox-publishing-release/SKILL.md` — store page metadata and localized experience assets.

## Starter templates

- `../scripts/LocalizationBridge.luau` — dynamic localization helper and LocalizationTable fallback module.

## Acceptance checks

- New user-facing strings have stable keys/source/context and a defined translation review state.
- Dynamic values use placeholders and do not break grammar or expose raw user content.
- Layout works with long translations and supported accessibility/text-size settings.
- Missing translations have a deliberate source-locale fallback; no key/placeholder mismatch remains.
- Player text is governed by communications policy, not treated as static UI copy.

## Sources

- Roblox [Add translations](https://create.roblox.com/docs/production/localization/add-translations): source entries, locale workflow and dynamic placeholders.
- Roblox [Manual translations](https://create.roblox.com/docs/production/localization/manual-translations): context, quality improvement and table management.
- Roblox [LocalizationTable reference](https://create.roblox.com/docs/reference/engine/classes/LocalizationTable): keys, sources, contexts and runtime replication implications.
- Roblox [Chat system guidelines](https://create.roblox.com/docs/chat/guidelines): boundary between player communication and ordinary UI text.
