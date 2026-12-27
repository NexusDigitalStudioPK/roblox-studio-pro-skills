# Player text and policy boundaries

Classify each text surface before implementing it:
- Built-in player chat: use TextChatService and Roblox's supported chat filtering/moderation flow.
- Non-chat player-authored text (signs, names, labels, bulletin boards): use the currently documented TextService filtering workflow appropriate to the audience/context.
- Developer-authored static text: still follow content, age-rating and platform policy requirements, but do not run it through a player-input pipeline unnecessarily.

Do not build a custom substitute filter or display unfiltered user text to another player. Preserve author/context metadata and provide report/moderation paths where required.

Before adding paid random items or restricted content, check the current PolicyService and Creator Hub guidance for the actual experience configuration and player region. Keep evidence of asset ownership/license.

References:
- https://create.roblox.com/docs/chat
- https://create.roblox.com/docs/reference/engine/classes/TextService
- https://create.roblox.com/docs/reference/engine/classes/PolicyService
- https://create.roblox.com/docs/production/publishing/experience-guidelines
