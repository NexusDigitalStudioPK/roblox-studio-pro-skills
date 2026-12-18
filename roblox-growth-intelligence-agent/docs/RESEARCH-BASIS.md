# Research Basis: Roblox Growth, Discovery and Player Retention
Compiled 2026-12-12. Non-Roblox research generates hypotheses; it does not reveal Roblox's private RFY ranking formula.

## Roblox-specific research
### Wang et al. — Solving the Content Gap in Roblox Game Recommendations: LLM-Based Profile Generation and Reranking (KDD OARS Workshop)
https://about.roblox.com/publications/solving-content-gap-roblox-game-recommendations-llm-based-profile-generation-reranking
Roblox researchers describe extracting structured game attributes such as genre and gameplay objectives from sparse/inconsistent game text and player interactions, then applying LLM-based re-ranking. Practical implication: metadata and actual gameplay should communicate the same genre and objective. Limit: does not disclose creator-facing RFY weights or prove any single metadata edit increases reach.

## Peer-reviewed player-retention / churn studies
### Hadiji et al. — Predicting Player Churn in the Wild (2014)
https://ml-research.github.io/papers/hadiji2014predicting.pdf
Cross-game F2P churn research; studies general behavioral features such as playtime, session length and session intervals. Agent implication: examine temporal behavior, frequency and gaps, not just total session time. Limit: different games/platforms; predictive association is not causal proof.

### Rothmeier, Pflanzl, Hüllmann & Preuss — Prediction of Player Churn and Disengagement Based on User Activity Data of a Freemium Online Strategy Game (2020), IEEE Transactions on Games
https://doi.org/10.1109/TG.2020.2992282
Case study on The Settlers Online comparing churn definitions and classifiers. Implication: define churn carefully; separate inactivity from temporary disengagement; use rolling windows. Limit: one strategy game; reported model performance is not expected Roblox accuracy.

### Weiss & Vilenchik — Predicting Churn in Online Games by Quantifying Diversity of Engagement (2023), Big Data
https://doi.org/10.1089/big.2022.0109
Models engagement as a temporal process across multiple behavioral dimensions. Implication: investigate whether players' meaningful activity narrows before they leave; offer multiple viable activity paths where appropriate. Limit: does not establish Roblox ranking signals.

### Mustač, Bačić, Skorin-Kapov & Sužnjević — Predicting Player Churn of a Free-to-Play Mobile Video Game Using Supervised Machine Learning (2022), Applied Sciences 12(6), 2795
https://doi.org/10.3390/app12062795
Studies churn prediction in a mobile F2P game. Implication: start with simple interpretable baselines before ML; track data quality. Limit: mobile context, not Roblox.

### Che & Dutta — Improved Retention Analysis in Freemium Role-Playing Games by Jointly Modelling Players' Motivation, Progression and Churn (2022), JRSS Series A 185(1), 102–133
https://doi.org/10.1111/rssa.12730
Jointly models engagement, collaboration, achievement/progression and churn. Implication: inspect progression blockers and how effort maps to achievement. Limit: freemium RPG context.

### Guo & Liu — Online Game Player Churn Prediction Based on Multiplex Social Influence Through Network Embedding (2026), PLOS ONE
https://doi.org/10.1371/journal.pone.0356200
Recent online-game churn research incorporates multiplex social influence and network structure. Implication: inspect meaningful social connections and repeat co-play where genre-fit exists. Limit: prediction research is not a reason to force invites or manipulate social graphs.

### Loria & Marconi — Exploiting Limited Players' Behavioral Data to Predict Churn in Gamification (2021), Electronic Commerce Research and Applications 47, 101057
https://doi.org/10.1016/j.elerap.2021.101057
Shows time investment, gameplay length and consistency can inform churn prediction in gamification. Implication: begin with a small interpretable feature set. Limit: gamification is not equivalent to a full Roblox experience.

## First-time experience / tutorial research
### Passalacqua et al. — Demystifying the First-Time Experience of Mobile Games: The Presence of a Tutorial Has a Positive Impact on Non-Expert Players' Flow and Continuous-Use Intentions (2020), Multimodal Technologies and Interaction 4(3), 41
https://doi.org/10.3390/mti4030041
Lab study with 40 participants found tutorial presence helped non-expert players' perceived flow and continuous-use intentions in a simple mobile game; effect differed by expertise. Implication: test contextual, skippable, progressive tutorials. Limit: small lab sample and mobile context.

## Recommender-system research
### Maslowska, Malthouse & Hollebeek — The Role of Recommender Systems in Fostering Consumers' Long-Term Platform Engagement (2022), Journal of Service Management 33(4/5), 721–732
https://doi.org/10.1108/JOSM-12-2021-0487
Conceptual framework connects recommender-system use with longer-term platform engagement/disengagement. Implication: clicks are intermediate; evaluate post-click experience. Limit: general platform framework, not Roblox ranking documentation.

### Raza et al. — A Comprehensive Review of Recommender Systems: Transitioning from Theory to Practice (2026), Computer Science Review 59, 100849
https://doi.org/10.1016/j.cosrev.2025.100849
Broad review of filtering, deep, graph and language-based recommender approaches. Implication: avoid simplistic keyword-ranking myths. Limit: general survey, not Roblox-specific.

## Official Roblox sources — highest authority for platform behavior
- Discovery: https://create.roblox.com/docs/discovery
- Discovery FAQ: https://create.roblox.com/docs/discovery-faq
- Analytics: https://create.roblox.com/docs/production/analytics
- Acquisition: https://create.roblox.com/docs/production/analytics/acquisition
- June 15, 2026 RFY long-term retention update: https://devforum.roblox.com/t/recommended-for-you-algorithm-improvements-that-better-value-long-term-retention/4684575
- 2026 Home changes: https://devforum.roblox.com/t/how-we-are-improving-home-this-year/4502571
- 2025 RFY algorithm / analytics update: https://devforum.roblox.com/t/boost-your-discovery-with-the-improved-recommended-for-you-algorithm-and-analytics-for-creators/3587441

## Community research supplied by project owner — anecdotal tier
- https://devforum.roblox.com/t/understand-the-roblox-algorithm/2772921
- https://devforum.roblox.com/t/my-research-on-the-roblox-algorithm-discovery-for-experiencesgames/2707618
- https://devforum.roblox.com/t/how-does-the-roblox-algorithm-work-its-complicated/3179057
- https://devforum.roblox.com/tag/algorithm/178
- https://devforum.roblox.com/t/this-is-how-my-game-got-on-the-algorithm-ideas/3794592
- https://devforum.roblox.com/t/how-do-i-get-my-game-on-roblox-home-recommendation/2971239
- https://devforum.roblox.com/t/roblox-discoverability-algorithms/2443444
Verify dates, author and context. Treat developer experiences as anecdotes, never universal formulas.

## Practical synthesis
Official docs define current platform signals. Roblox research informs content understanding. Academic studies inform hypotheses about churn, progression, tutorials, social connections and temporal engagement. The target game's own analytics and playtests decide which hypothesis is worth acting on. Research → inspect → diagnose → test → measure → learn.

## Additional research added in the December 2026 review

### Wang et al. — Deciphering Explicit and Implicit Features for Reliable, Interpretable, and Actionable User Churn Prediction in Online Video Games (IEEE Transactions on Visualization and Computer Graphics, 2025)
https://doi.org/10.1109/TVCG.2024.3487974
PubMed record: https://pubmed.ncbi.nlm.nih.gov/39471127/
The paper studies explicit and implicit behavioral/social features for churn prediction in online video games. Practical use: when authorized game telemetry supports it, inspect social interaction patterns alongside individual activity and prefer interpretable signals that lead to a concrete product intervention. Transfer limit: do not assume its feature set or predictive performance transfers to Roblox or a specific genre; the agent must check the paper's full methods before making detailed claims.

### "Do they like your game? Early-stage churn prediction using a two-phase neural network system" (Engineering Applications of Artificial Intelligence, 2025, 144, 110102)
https://doi.org/10.1016/j.engappai.2025.110102
The study uses a large mobile free-to-play dataset and first-session/tutorial features to predict early churn, then reports a real-world split test for a retention intervention. Practical use: collect first-session milestone completion and behavioral events, and investigate friction before a player leaves. Transfer limit: the study concerns mobile games, not Roblox RFY. Its reported effect is study-specific and must never be promised for a Roblox experience.

### Petersen, Thomsen, Mirza-Babaei & Drachen — Evaluating the Onboarding Phase of Free-to-Play Mobile Games: A Mixed-Method Approach
https://vbn.aau.dk/en/publications/evaluating-the-onboarding-phase-of-free-toplay-mobile-games-a-mix/
Peer-reviewed conference proceeding record. It supports mixed-method onboarding evaluation: combine observed play, engagement traces and player feedback rather than relying only on a dashboard metric. Transfer limit: mobile F2P context; use as a method template, not an expected Roblox outcome.

## Research-to-action translation matrix
| Evidence area | What the agent should inspect | Candidate intervention | Roblox validation |
|---|---|---|---|
| Roblox semantic game understanding | Whether title/description/media communicate actual genre, verbs and objectives | Rewrite metadata to be precise; replace misleading imagery | Check quality notices, RFY PTR, first-play bounce and player expectation feedback |
| First-time experience | Step-by-step funnel, time to first meaningful action, tutorial abandonment, novice confusion | Short contextual guidance, teach-by-doing, optional detail, faster first payoff | Instrument funnel events; run a controlled tutorial variant; inspect bounce and D1 |
| Early churn prediction | First-session milestones, device/performance, acquisition source, failure points | Fix the highest-friction step; do not build a churn-prediction ML model before reliable telemetry | Compare equivalent source/device cohorts; check first-session bounce and D1 |
| Engagement diversity | Variety of meaningful actions and progression paths over time | Add meaningful choice or alternate playstyles only where the core fantasy supports it | Check repeat-play behavior, play days and qualitative player feedback |
| Social dynamics | Intentional co-play, party friction, repeat co-play and whether solo play remains satisfying | Improve optional party joining, co-op goals or shared progression | Check intentional co-play days and solo retention guardrails |
| Long-horizon retention | D1, D2–7, D8–28 cohort progression and content exhaustion | Add mastery, deeper goals, endgame or meaningful updates | Evaluate matching RFY cohorts over the relevant time windows |

## How to use these studies responsibly
- Do not combine study effect sizes into a synthetic "expected lift".
- Do not train a churn model from tiny or biased samples. Start with transparent funnel rates and descriptive cohorts.
- Do not label a player "at risk" to pressure them with notifications or purchases. Use aggregate friction patterns to improve the experience.
- Do not equate session length with enjoyment. Check whether players are progressing, choosing to continue and returning voluntarily.
- For every paper, distinguish prediction from causation. A predictive feature is not automatically a product lever.
- If the full paper is paywalled or only an abstract/metadata record is accessible, say so and do not invent methods or findings.
