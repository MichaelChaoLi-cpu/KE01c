# Response to reviewers and editors of manuscript number JRESS-D-26-07955

# Revision Summary

We thank the Associate Editor and the three reviewers for asking us to clarify what the assessment adds to reliability analysis and how far the evidence supports its use in Kumamoto. We made eight main revisions.

- We reorganized the Introduction and Figure 1 around three questions: Can a fire base reach a neighborhood within 10 minutes? How much does modeled loss increase if one base becomes unavailable? How much benefit does a fixed road repair plan retain if other roads fail?
- We added Table 1 to document the 62,945 populated cells, 81 eligible fire bases, road network, and candidate actions. We explain why we chose the 10-minute threshold and the 3% nominal failed-length target, and identify the 5 km blocks and 0.70 correlation between closure scores as stress-test assumptions.
- We compared the modeled road exclusions with ten closures mapped independently on 2 August 2026. Of the mapped closure length, 33.9% aligned only with excluded roads and 64.0% only with roads the model retained. We explain why these discrepancies limit operational interpretation.
- We revised the facility exposure score so that cells with no matching facility record receive zero exposure and recalculated the affected results. We also tested how priorities change across three water supply scenarios. Only 59.0% of the top-decile cells for the facility objective appeared in all three scenarios (Table B2).
- We now report both the loss from removing each fire base and its share of summed removal losses (Table 5). We show why water stress increases total modeled loss but leaves the removal losses and rankings unchanged when the water penalty is held fixed.
- We distinguish bringing in an additional engine and crew from moving an existing unit. We tested 162 one-for-one relocations. In 74 of the 128 cases involving a donor base connected to the event road network, modeled loss fell but fewer residents remained within a 10-minute drive of a response origin (Table B3).
- We separate each intervention’s total benefit from the additional benefit of priority selection over a baseline in the same class (Table 6). Of 19 feasible comparisons, 15 favored priority selection, three tied, and one favored the baseline. We also compared the plans in the same 300 simulated road states at budget level 3 (Table B4).
- We added a Results subsection and expanded the Discussion to distinguish stable fire-base rankings from the robustness of a particular repair plan. At budget level 3, the length-aware priority plan retained a median of 99.00% of its event-case benefit but as little as 11.16% in the worst of the 300 states (Figure B2). Table B5 examines how retention varies with section count and total length exposed to the event across 15 distinct plans.

The responses below explain these revisions and the remaining limitations.

# Editor

Associate Editor: The paper addresses a topic relevant to the journal’s scope. However, the reviewers raised substantial concerns regarding the methodological contribution to conditional reliability assessment, the justification and calibration of key modelling assumptions, and the lack of independent validation of the proposed framework. Particular attention should be given to the formulation of fire-base criticality, the representation of interactions among the different infrastructure systems, and the robustness and practical significance of the reported intervention benefits. The authors should also clarify the original scientific contribution beyond the integration of existing methodologies and ensure that the conclusions are adequately supported by the numerical results. A major revision is therefore necessary. The authors are expected to thoroughly address all reviewer concerns and revise the manuscript accordingly. The revised manuscript will be sent to the same referees for re-review; a detailed point-by-point response to their comments and a version of the manuscript with highlighted changes must accompany the resubmission.

**Response:**
Thank you for asking us to clarify what a planner can learn from this assessment beyond combining existing methods. The revised Introduction and Figure 1 explain how we distinguish the probability of timely access from dependence on a particular base and the performance of a repair plan. In particular, stable base rankings do not establish that a repair plan will keep its benefit. We test that question directly by holding the selected road sections fixed and comparing loss with and without their restoration in each simulated state. The Discussion now contrasts these questions with our earlier Kumamoto study of ambulance dispatch and transport to hospital (Li & Managi, 2026c). The contribution lies in showing which decisions each measure can support under incomplete observations, not in a new sampling algorithm.

"The three outputs distinguish service reliability, fire-base criticality, and the robustness of a fixed restoration plan."
(Page 8, Lines 163–164)

In Data and Methods, we distinguish the assumptions we vary from quantities we can estimate from observations. For example, we calibrate failure intensity to reproduce a specified share of road length in expectation before applying the event exclusions. We do not infer that share from earthquake damage.

"The 3% target is a study design choice, not an estimate from earthquake observations or a fragility curve."
(Page 18, Lines 386–387)

The independent closure map provides a partial check on the road exclusions, and the disagreement is substantial. Most of the mapped closure length aligned only with roads that the model retained. The two expressway closures account for 82.4% of the length aligned only with excluded roads. We therefore report the comparison by road class as well as for the full set of closures. The map lacks a representative sample of open roads, and we have no paired departure and arrival records for fire engines. We therefore cannot establish network-wide accuracy or validate travel times.

"Of the 27.11 km traced on the closure map, 9.18 km (33.9%) aligned only with roads excluded by the warning-zone rule and 17.35 km (64.0%) only with roads the model retained. A further 0.48 km aligned with both groups and 0.10 km with neither."
(Page 28, Lines 596–598)

We also clarify the limits of the infrastructure interactions in Equation 6 and Table 5. Removing a base changes travel times and backup coverage through rerouting. Water stress can change neighborhood priorities, but the model does not allow it to change a crew’s ability to suppress a fire. We therefore interpret criticality as dependence on a response origin for access.

"The additive water term in Equation 6 is identical with and without the base and cancels when we subtract the two system losses. Only the change in the accessibility penalty contributes to the removal loss."
(Page 22, Lines 467–469)

Finally, the Results and Discussion now quantify how much the choice of sites or sections adds to the benefit of intervening. At budget level 3 in the event case, priority selection improves the reduction in system loss by 0.002590 percentage points for staging and 0.077805 percentage points for section-count restoration. The paired comparisons show why we limit our conclusions to the specified alternatives within each class. The budgets do not establish equal costs across classes.

"At budget level 3, the two staging plans share two of their three sites. Staging reduces loss under both rules, but the slight advantage of the priority plan in the event case reverses in 26% of simulated states. For section-count restoration, the advantage is small in absolute terms but persists in 294 of 300 states."
(Page 34, Lines 734–737)

# Reviewer 1

## Overall Comment

Using the 2026 Kumamoto earthquake as a case study, this paper assesses how road disruption affects fire-service accessibility, fire-base criticality, and the benefits of emergency interventions. Two issues require particular attention. First, the manuscript provides no independent validation of the modeled post-earthquake road conditions or fire-engine travel times. Second, the water-supply term cancels out when the loss associated with removing a fire base is calculated. This limits the model’s ability to assess interactions among the road, water-supply, and firefighting systems. I recommend major revision.

**Response:**
Thank you for identifying these two limitations. We agree that the road scenario needs an independent check and that the fire-base ranking cannot show how a water outage affects suppression. We now distinguish what we can check against observations from what follows from the model assumptions.

**Road conditions and travel times.** We compared the roads excluded by the landslide warning-zone rule with ten documented closures that we did not use to define the exclusions. At 20 m, 33.9% of the mapped closure length aligned only with excluded roads and 64.0% only with retained roads. To show how the two long expressway closures affect the pooled result, we now distinguish the share of mapped closure length from the share of eligible network length in each class:

"At 20 m, we also calculate the share of mapped closure length aligned only with excluded roads for each road class. For comparison, we divide the excluded length in each class by its total eligible length across the prefecture."
(Page 18, Lines 372–375)

"At 20 m, this share was 38.2% for the two expressway closures and 22.1% for the eight prefectural road closures. The expressways accounted for 82.4% of the 9.18 km aligned only with excluded roads. Across the prefecture, the model excluded 15.7% of eligible expressway length and 31.5% of eligible prefectural road length."
(Page 28, Lines 599–603)

The comparison differs by road class. The share of mapped closure length aligned only with excluded roads was higher than the network exclusion share for expressways and lower for prefectural roads. The Discussion explains why the pooled percentage cannot establish network-wide accuracy or validate fire-engine travel times:

"The share aligned only with excluded roads exceeded the network exclusion share for expressways but fell below it for prefectural roads. The pooled share gives greater weight to the two long expressway closures and does not measure network-wide accuracy. Spatial alignment cannot confirm road identity, and the snapshot lacks a representative sample of open roads. We also lack paired departure and arrival records for individual fire-engine trips and therefore cannot assess travel-time errors."
(Page 40, Lines 864–870)

"Broader empirical validation would require observed passability, travel, water, and dispatch outcomes; physical calibration would require hazard and component-fragility information and, for suppression, hydraulic and fire-process inputs."
(Page 41, Lines 885–888)

**Water supply and fire-base criticality.** We agree that the water term cancels in Equation (6). For a given road state and exposure objective, we hold the water constraint fixed when we remove a base. It therefore adds the same amount to system loss with and without that base (Page 22, Lines 466–469). We checked this implication across both road conditions and all three exposure objectives:

"For both normal and event roads, the bounded water constraint increased total conditional consequence under all three exposure objectives. Removal losses and shares were unchanged to numerical precision, and all 81 bases retained their ranks within each comparison."
(Page 31, Lines 661–664)

The ranking measures how difficult it is for other bases to maintain travel-time coverage and backup access. The unchanged rankings follow from the additive formulation. They do not imply that water shortages have no effect on firefighting. As we explain in the Discussion (Page 36, Lines 772–776), assessing that interaction would require water availability to affect the service each base can provide.

## Comment 1

Equation (5) estimates the probability that a fire engine can reach a grid cell within 10 minutes under a specified road-failure mechanism, assuming that the modeled bases are available and vehicles can depart immediately. Please state these conditions when the metric first appears and explain how vehicles already committed elsewhere, simultaneous fires, and turnout time affect its operational interpretation.

**Response:**
Thank you for asking us to clarify when the 10-minute interval begins and which engines are available. Equation (5) estimates the probability of reaching a cell within 10 minutes of departure under the specified road-failure scenario. We assess one cell at a time, so coverage of several cells does not imply that crews can serve them simultaneously.

The Abstract and Introduction now state the availability and immediate-departure assumptions:

"We assume that each eligible base has an engine ready to depart immediately."
(Page 1, Lines 13–14)

"We assess each cell separately, assuming that all modeled bases are available and that engines can depart immediately."
(Page 4, Lines 63–64)

The Methods section explains how turnout time would reduce the time available for travel:

"Equation 5 measures travel time from departure. If the 10-minute limit also included turnout time, each minute spent preparing to depart would leave one minute less for travel."
(Page 19, Lines 391–392)

The Discussion explains why an engine committed elsewhere or competing calls can delay arrival even when a route meets the travel-time threshold:

"An engine already responding to another incident may be unavailable, and simultaneous fires may compete for the same engine. Crews may then have to respond from a more distant base, or an incident may have to wait for an engine. The modeled probability measures travel-time coverage, not the probability of arrival within 10 minutes of a call or of successful suppression."
(Page 40, Lines 872–877)

## Comment 2

Lines 289–295 describe road closures and speed reductions based on road class, emergency transport route designation, and overlap with secondary-hazard zones. Please specify the date or period represented by this scenario. Report separately the total length of roads with closures documented during that period and the total length for which restrictions were inferred from model rules.

**Response:**
Thank you for asking us to distinguish documented closures from modeled restrictions. In Data and Methods, we now distinguish the ten documented closures we could identify in Kumamoto Prefecture at 14:00 Japan Standard Time on 2 August 2026 (approximately 27.0 km) from the 7,896.84 km excluded by the landslide warning-zone rule in our early-response stress test. For the spatial comparison, we measure all ten lines on the same map (27.11 km), whereas the approximate total of 27.0 km uses reported lengths where available. Only 33.9% of the mapped length aligned exclusively with excluded roads. We now report this share separately for expressways (38.2%) and prefectural roads (22.1%). We also correct the earlier description of speed reductions: retained roads keep their baseline speeds. Figure 3 and Table 2 distinguish this rule from additional random road-section failures.

"The road scenario is a conservative stress test for the early response to the 28 July 2026 earthquake, not a reconstruction of conditions on a particular day."
(Page 10, Lines 199–201)

"We count each mapped closure in Kumamoto Prefecture once and exclude reopened roads and sections open to emergency vehicles. The reported lengths of eight prefectural road sections sum to 7.20 km. For two expressway sections without reported lengths, we sum geodesic distances between successive map vertices on the WGS84 ellipsoid (19.79 km in total). The ten documented closures thus cover approximately 27.0 km in this snapshot."
(Page 13, Lines 262–267)

"The event-specific scenario excludes all eligible road edges classified as lying in a landslide warning zone or special warning zone. This rule alone removes 47,997 edges totaling 7,896.84 km, or 18.39% of the 42,949.40 km eligible network. Reported closures do not determine which edges we remove. Retained edges keep their baseline speeds."
(Page 17, Lines 358–362)

"The closure records do not establish a prefecture-wide total. Most of the mapped closure length aligned only with roads the model retained, so the warning-zone scenario should not be used to reconstruct actual closures. The share aligned only with excluded roads exceeded the network exclusion share for expressways but fell below it for prefectural roads. The pooled share gives greater weight to the two long expressway closures and does not measure network-wide accuracy. Spatial alignment cannot confirm road identity, and the snapshot lacks a representative sample of open roads. We also lack paired departure and arrival records for individual fire-engine trips and therefore cannot assess travel-time errors."
(Page 40, Lines 862–870)

"Panel d maps the modeled chance of response within 10 minutes under additional random failures of junction-to-junction road sections."
(Page 45, Lines 17–18)

## Comment 3

Fire-base criticality is defined as the increase in system loss when a base is removed. Under the additive formulation in Equation (6), the water-supply term is identical before and after removal when road conditions, exposure, and other parameters are held fixed. It therefore cancels out. Consequently, even a substantial change in water availability has no effect on either the loss attributed to removing a base or the resulting ranking of bases. Please explain this property explicitly and discuss its implications for interpreting fire-base criticality.

**Response:**
Thank you for pointing out that the water term cancels in Equation (6). We agree. A change in the water constraint shifts system loss by the same amount with and without a given base. It therefore changes the level of conditional consequence but not the difference used to measure fire-base criticality. This is a property of the additive model, not evidence that water availability is unimportant for firefighting.

The Methods section now explains the cancellation and the condition for reporting normalized shares and ranks:

"For each removal, we hold road conditions, exposure, cell weights, and the water constraint fixed. The additive water term in Equation 6 is identical with and without the base and cancels when we subtract the two system losses. Only the change in the accessibility penalty contributes to the removal loss. We report shares and ranks only when the sum of removal losses is positive."
(Page 22, Lines 466–470)

We checked this result by comparing normal water reliance with bounded water stress for each of the 81 bases under two road conditions and three exposure objectives. The Results section reports the outcome:

"For both normal and event roads, the bounded water constraint increased total conditional consequence under all three exposure objectives. Removal losses and shares were unchanged to numerical precision, and all 81 bases retained their ranks within each comparison."
(Page 31, Lines 661–664)

The Discussion now distinguishes the ability of other bases to maintain access from the ability of crews to suppress a fire during a water outage:

"A high rank identifies a base that is difficult to replace in terms of travel time and backup coverage. It does not show how effectively crews can suppress a fire during a water outage. Assessing that interaction would require a model in which water availability affects the service each base can provide."
(Page 36, Lines 772–776)

## Comment 4

Equation (3) assigns a water-supply penalty of 1 to affected areas and 0 elsewhere. Please explain how the boundaries of the affected areas were determined and quantify the overlap among the sets of high-consequence grid cells under three water-supply conditions: normal supply, partial disruption, and complete unavailability.

**Response:**
Thank you for asking how we define the affected area and how much the high-consequence cells overlap across water-supply scenarios. We clarify the boundary in the Methods, summarize the overlap in the Results, and report all three pairwise comparisons and the three-way intersection in Table B2 of the separate Appendix.

The reported disruptions motivate the stress test, but they do not establish a ward-wide outage. The Methods now state:

"Kumamoto City reports describe water disruptions in the Jonan area of Minami Ward but do not establish the extent of hydrant failure. We therefore use the ward’s 2025 administrative boundary as a proxy for the stress test. Under network water unavailability, we assign a penalty of 1 to cells whose centroids fall inside the ward (2,985 of 62,945 populated cells) and 0 elsewhere. This assumption does not imply that all hydrants in the ward failed."
(Page 15, Lines 311–316)

We hold the event-specific road network and the ward boundary fixed. Of the cells in the top decile under normal supply, 5,275 of 6,295 for population, 5,287 of 6,295 for older-population vulnerability, and 337 of 571 for critical facilities remain in the top decile under both disruption scenarios. The Results summarize the contrast:

"With event-specific road conditions held fixed, top-decile membership varies most for the critical-facility objective. The share of top-decile cells common to all three water scenarios is 59.0% for critical facilities, 83.8% for population, and 84.0% for older-population vulnerability (Appendix Table B2)."
(Page 28, Lines 590–593)

Appendix B defines partial disruption as an intermediate penalty rather than an estimate of the proportion of failed hydrants:

"Inside the ward, the penalty is 0 for normal supply, 0.5 for partial disruption, and 1 for complete unavailability of network water. Outside the ward, it remains 0. The midpoint represents half the full penalty, not a measured loss of supply or a fraction of failed hydrants."
(Page 3, Lines 44–47)

For normal supply versus complete unavailability, the Jaccard indices are 0.721, 0.724, and 0.419 for the population, older-population vulnerability, and critical-facility objectives, respectively. The note to Table B2 in the separate Appendix distinguishes pairwise similarity from the percentage common to all three scenarios:

"Each pairwise column reports the number of cells selected in both scenarios, followed by the Jaccard index (intersection divided by union) in parentheses. The last column reports the number selected in all three scenarios and its percentage of the cells selected in any one scenario. Counts refer to grid cells, not people or facilities."
(Page 13, Lines 4–5)

## Comment 5

Equation (3) defines facility exposure as R(Qj), the percentile rank of the sum of facility weights in cell j. Equation (2) assigns the average rank to tied values. If many cells contain no facilities, their tied values of Qj=0 may therefore produce a positive facility-exposure score. Please clarify how the calculation handles these cells.

**Response:**
Thank you for identifying this problem. You are correct: in the original calculation, the tied zero counts received a positive average-rank percentile. We corrected Equation (3) and the calculation in “Conditional Fire Susceptibility and Exposure” so that a cell with no matched facility record receives zero facility exposure, while positive counts retain their average-rank percentiles across all 62,945 populated cells.

"Each matched record contributes one unit, regardless of facility type or capacity."
(Page 14, Lines 303–304)

"We assign tied counts their average rank before setting exposure to zero for unmatched cells. Zero facility exposure indicates no match in the inventories, not necessarily the absence of a facility."
(Page 15, Lines 307–309)

The distinction between exposure and consequence matters here. We rank facility consequences only among the 5,709 cells with matched records. Otherwise, setting the other 57,236 scores to zero would place every matched cell in the top decile of the full grid. The revised “Conditional Consequence and Fire-Base Criticality” section distinguishes this map threshold from the sample used to assess fire-base removal.

"We rank population consequences across all populated cells and facility consequences only across cells with at least one matched record. In each group, we use the average rank for ties and select cells with a consequence percentile of at least 0.90."
(Page 21, Lines 442–445)

"Unmatched cells have zero facility consequence and no facility percentile. For the facility objective, each base removal includes all cells with matched records, not just the top decile."
(Page 21, Lines 445–447)

The population screen is unchanged. The revised Results and Figure 2 now distinguish the two screening populations.

"Figure 2a shows the 6,295 population-priority cells without a water penalty. Kumamoto City’s five wards account for 1,616 cells (25.7%). Yatsushiro City has the most cells (536), followed by Higashi Ward (443); Minami Ward has 307 (Table 4)."
(Page 27, Lines 571–574)

"Of the 62,945 populated cells, 57,236 had no matched facility record and received zero facility exposure. The remaining 5,709 cells contained 9,321 records. Figure 2b highlights 571 of these cells, containing 942 records across the five facility types."
(Page 27, Lines 577–580)

"Panel b shows the top 10% of cells with matched facility records by facility consequence. Both panels use event-specific road access without a water penalty."
(Page 44, Lines 8–10)

We also recalculated facility-weighted removal losses and updated the comparisons across road states in the Results, Appendix Table B1, and the Abstract.

"Under the facility objective, Yatsushiro Fire Station ranked first on event roads, accounting for 7.204% of summed removal losses."
(Page 30, Lines 643–644)

"The minimum Spearman correlations were 0.960 for length-dependent failures, 0.888 for spatially clustered failures, and 0.956 for hazard-weighted failures. The corresponding minimum shares of the event-road top ten retained were 80%, 80%, and 90%."
(Page 31, Lines 667–670)

"Base rankings had a median correlation of 0.998 across 90 state–objective comparisons."
(Page 1, Lines 21–22)

## Comment 6

Population already enters the exposure measure through the percentile transformation in Equation (3). Equation (6) then applies the weight qj when aggregating consequences across cells. For each of the three assessment objectives, please specify whether cells receive equal weights, population weights, or another set of weights, and explain what the resulting aggregate score represents.

**Response:**
Thank you for asking us to clarify the role of qj. In Equation (6), qj equals one for every populated cell under all three objectives. Equal weights do not imply equal contributions. Equation (3) uses the percentile of log population for the population objective, averages that percentile with the percentile of the older-population share for the vulnerability objective, and uses the percentile of matched facility counts for the facility objective, with zero exposure for unmatched cells. The sum therefore measures total conditional consequence under the selected objective and scenario, not the number of people or facilities affected.

The Analytical Framework and Conditional Consequence sections now state how we aggregate cell scores:

"In the grid analysis, each populated cell enters the sum once, with a weight of one."
(Page 12, Lines 244–245)

"For the population, older-population vulnerability, and critical-facility objectives, we set every cell weight to one. Equation 3 already accounts for exposure, so we apply no additional population or facility-count multiplier when summing the scores. Each sum is a dimensionless measure of total conditional consequence under the chosen objective, not a count of people or facilities. A cell without a matched facility contributes zero through its exposure, not through its aggregation weight."
(Page 21, Lines 433–439)

We also clarify how resident counts enter site selection in the Intervention Evaluation section and coverage percentages in the Results:

"We evaluate every strategy under the population objective. The population-based comparison rules for staging and water support use resident counts to select sites or areas, not to weight the resulting cell scores. Percentage reductions use the same pre-intervention loss as their denominator."
(Page 23, Lines 484–487)

"The coverage percentages weight cells by their resident counts, whereas the municipal consequence total sums the population-objective scores without further weighting."
(Page 29, Lines 610–612)

## Comment 7

Table B1 shows that omitting the firebreak component yields a rank correlation of 0.931 across all cells, yet the Jaccard similarity between the two sets of top-decile cells is only 0.378. Resource allocation depends on which areas receive the highest priority. The high overall correlation therefore provides limited evidence that the same areas would be selected under both specifications.

**Response:**
Thank you for pointing out that a high correlation across all cells can mask substantial changes in which cells receive the highest scores. We agree. The revised Methods distinguish overall rank agreement from top-decile overlap, Appendix B reports the cell counts behind both measures, and the Discussion limits the interpretation to susceptibility screening.

The Methods define the two comparisons:

"For each omitted component, we compare susceptibility scores with the equal-weight reference using Spearman’s rank correlation across all cells, assigning average ranks to ties. We measure overlap between the two sets of top-decile cells using the Jaccard index, the number of cells in both sets divided by the number in their union."
(Page 15, Lines 320–323)

The separate Appendix (Section B) gives the sample size and the cutoff rule:

"When we omit the firebreak component, Spearman’s rank correlation across the 62,945 populated cells is 0.931 (Table B1). Each top decile contains 6,295 cells, with no tie at either cutoff."
(Page 2, Lines 28–30)

The Jaccard index uses all cells that appear in either set as its denominator. To show how many of the original priorities remain, we also report the share retained from the reference set. The separate Appendix provides the counts:

"The two sets share 3,455 of the 9,135 cells in their union (Jaccard index = 0.378). Thus, 3,455 of the original 6,295 cells remain in the top decile (54.9%), while 2,840 leave and 2,840 enter."
(Page 2, Lines 30–32)

The Discussion explains why this sensitivity check cannot establish that resource allocation would remain unchanged:

"When we omit the firebreak component, the overall susceptibility rankings remain strongly correlated (Spearman’s rank correlation = 0.931), yet 45.1% of the cells in the original top decile leave it (Appendix Table B1). This comparison concerns susceptibility alone. It does not establish whether the same neighborhoods would receive resources."
(Page 39, Lines 840–844)

## Comment 8

In Table 4, each base’s share uses the sum of all individual base-removal losses in that scenario as its denominator. This sum can differ between the normal-road and post-earthquake scenarios. An increase in a base’s share is therefore insufficient to establish that the absolute loss associated with its removal has also increased.

**Response:**
Thank you for pointing out that the denominator changes across road scenarios. We agree that a larger share does not establish a larger removal loss. We now report both measures in Table 5 (formerly Table 4) and distinguish them in the Abstract, Methods, Results, and Figure 4 note.

The Methods clarify which measure supports each comparison:

"For each exposure objective and road state, we divide each base’s removal loss by the sum of the 81 individual removal losses. Because this sum can change across road states, we use raw losses to compare the magnitude of the removal effect and shares to compare relative importance."
(Pages 22–23, Lines 470–473)

The last two columns of Table 5 now give the removal losses on normal and event roads for each of the 20 bases, alongside their shares. The table appears under the following heading:

"Table 5. Fire-base leave-one-out criticality"
(Page 53, Line 2)

For the population objective, the denominator fell by 21.0%. At ten of the 20 bases, the share rose even though the removal loss fell. The Results contrast two bases in Yatsushiro:

"For the population objective, the sum of all 81 removal losses fell from 3,507.236 on normal roads to 2,770.279 on event roads. Among the 20 highest-ranked bases on event roads (Table 5), 19 gained share, but only nine had larger removal losses. At Yatsushiro Fire Station, removal loss fell from 214.001 to 210.646 even as its share rose from 6.102% to 7.604% (+1.502 percentage points). By contrast, at the Yatsushiro Shinkai branch, both removal loss (161.833 to 163.490) and share (4.614% to 5.902%) increased."
(Page 31, Lines 654–659)

The Abstract now reports both changes for Yatsushiro Fire Station:

"Yatsushiro Fire Station’s population-weighted removal loss fell under disruption (214.0 to 210.6), yet its share rose (6.1% to 7.6%)."
(Page 1, Lines 19–20)

Figure 4 continues to show shares. Its note clarifies the limit of that comparison:

"Each road scenario has its own denominator, so a larger share does not necessarily mean a larger removal loss (Table 5)."
(Page 46, Lines 24–25)

## Comment 9

Lines 364–367 treat temporary staging sites as additional response origins. If vehicles and crews are reassigned from existing bases, the analysis should account for any loss of coverage in their original service areas. If they come from external reinforcements, please specify the additional resources and the conditions under which they are available. A comparison that holds total firefighting resources fixed would help distinguish the benefit of repositioning resources from that of adding capacity.

**Response:**
Thank you for pointing out that adding a response origin and relocating an existing one have different implications for coverage. We now distinguish these scenarios in the Methods, Results, and Discussion and identify external reinforcement as the assumption behind Figure 5 and Tables 2 and 6. The Intervention Evaluation section specifies the resources and their assumed availability:

"In the main staging scenario, each selected site receives one additional fire engine and crew from outside the modeled 81-base system. We assume that the crew and engine are already on site and ready to depart immediately throughout the assessment period. No original base gives up an engine or crew. We do not model mobilization time or assume that such reinforcements were actually available after the earthquake."
(Page 24, Lines 501–506)

We also compare the two scenarios at the same selected sites. Because we lack base-level fleet and staffing records, we hold the number of modeled response origins fixed, not a verified number of vehicles or personnel. Section B of the separate Appendix describes the comparison:

"At budget level 1, the consequence and population rules each select one site from the same 35 candidates. We keep each selected site fixed and replace each of the 81 original response origins in turn, giving 162 comparisons. Each comparison retains 81 nominal origins. We assume that the relocated engine and crew are ready at the new site and that the original base no longer provides a response. This tests the loss of one modeled origin, not the effect of moving a single engine from a base with a known fleet."
(Page 3, Lines 58–63)

We recompute travel times and backup coverage for all 62,945 populated cells and account for losses in areas served by the original base. The note to Table B3 in the separate Appendix explains how these losses enter the comparison:

"Mean gain and mean loss are sums of cell-level decreases and increases in consequence scores, respectively, averaged across the listed removals. Mean net reduction (%) is the mean difference between gains and losses divided by pre-intervention system loss and multiplied by 100. Each removal has equal weight."
(Page 13, Lines 8–9)

The distinction matters because the road scenario excludes the access links of 17 bases. Replacing one of them increases the number of connected origins from 64 to 65. We report those 34 comparisons separately, without assuming that crews can leave disconnected bases. The Results compare reinforcement with the 128 relocations that keep 64 origins connected:

"At budget level 1, we test 162 one-for-one relocations at the two selected sites (Appendix Table B3). Across the 64 bases connected to the event road network, the mean reduction in system loss is 0.165% for the consequence rule and 0.137% for the population rule, compared with 0.356% and 0.327% under external reinforcement. In 74 of these 128 relocations, system loss falls but fewer residents are within a 10-minute drive of a response origin."
(Page 33, Lines 701–706)

Of the 107 relocations that reduce system loss in this group, only 33 also increase the population covered within 10 minutes. The Discussion explains why the two measures can diverge:

"Relocation also requires checking which neighborhoods lose coverage when a crew leaves its original base. Shorter trips or more backup options in high-consequence cells can lower system loss even if other neighborhoods lose their only response origin within a 10-minute drive. A lower score alone therefore cannot establish that a move protects more residents within the time threshold."
(Page 39, Lines 850–854)

## Comment 10

With a budget of three temporary staging sites, the prioritized plan and the population-based baseline reduce total modeled consequence by 1.009% and 1.007%, respectively, a difference of only 0.002 percentage points. Under the road-length budget of five units, the respective benefits are 21.363 and 21.368, with the prioritized plan performing slightly worse. Please report absolute differences alongside relative gains and revise the statement in the abstract that prioritized actions “matched or exceeded” the baselines to reflect the full set of results.

**Response:**
Thank you for pointing out that the original wording obscures both the near tie for staging and the small shortfall relative to the baseline at road length budget level 5. We now report absolute and relative differences together in Table 6 and replace the general claim in the Abstract with a count of outcomes:

"Of 19 feasible comparisons, 15 favored priority plans, three tied, and one favored the baseline."
(Page 1, Lines 20–21)

The Methods distinguish the baseline plan’s gain from the system loss before any intervention:

"We subtract the baseline plan’s gain from the priority plan’s gain and report the difference in score units. The difference between the two percentage reductions is the gap in percentage points. We divide the gain difference by the baseline plan’s gain to express relative gain as a percentage. This percentage is undefined when the baseline gain is zero."
(Page 23, Lines 487–491)

The Results account for all 20 budget comparisons, including the one in which neither rule can select a road section. These counts refer to the event scenario, not the 300 simulated road states in Appendix Table B4:

"Across budget levels 1–5 in the event scenario, the priority plan yielded a larger reduction in 15 of 19 feasible comparisons. Both rules selected the same actions at staging levels 2 and 5 and water support level 1. Under the length budget, no road section fit at level 1. At level 5, the priority plan reduced loss by 21.363 score units versus 21.368 for the baseline, a shortfall of 0.0050 units (0.000022 percentage points, or 0.024% of the baseline gain)."
(Page 32, Lines 681–686)

Table 6 shows the paired values at budget levels 1, 3, and 5. Its note explains the sign convention and why differences calculated before rounding can differ from those obtained by subtracting the displayed values:

"Both differences are P minus B. The reduction gap is in percentage points (pp). Relative gain is the gain difference divided by B’s gain, expressed as a percentage. NA indicates zero baseline gain. Differences use unrounded values. At road length budget 1, no section fits under either rule."
(Page 54, Lines 4–5)

For three staging sites, subtracting the displayed percentages gives 0.002 percentage points. Using the original values before rounding gives 0.002590 percentage points. Figure 5b now displays three decimal places so that the two bars no longer both read 1.01%. The Discussion puts the staging and road-section comparisons on the same scale:

"For staging, the priority plan reduces loss by only 0.5907 additional score units (0.002590 percentage points), a gain of 0.257% over the baseline. For section-count restoration, the additional reduction is 17.7410 units (0.077805 percentage points). The relative gain of 287.289% reflects the small baseline gain of 6.175 units, not a comparable percentage reduction in total loss."
(Pages 36–37, Lines 788–792)

The Conclusion now limits the staging and section-count comparison to budget level 3 and explicitly notes the slight advantage of the baseline under the road length budget at level 5.

# Reviewer 2

## Overall Comment

This paper presents a conditional scenario framework for assessing post-earthquake firefighting reliability and fire-base criticality in Kumamoto Prefecture. Several issues need to be addressed.

**Response:**
Thank you for your careful review. We revised the Abstract and Methods to distinguish the 28 July 2026 Kumamoto earthquake from the road disruptions we simulate. We explain why we chose the 10-minute driving threshold and the nominal 3% share of failed road length, and how we generate spatially clustered failures. Table 1 reports the scale of the analysis and the number of candidate interventions. The Results also explain why we highlight the three cities with the most residents outside 10-minute driving coverage and use all five wards of Kumamoto City for comparison.

We added a Results subsection on how much benefit fixed road-restoration plans retain under additional road closures. The 11% reported in the Abstract is the rounded minimum for the length-aware priority plan at budget level 3. The comparison with the section-count plan shows why the minimum alone can be misleading:

"Across the same 300 simulated road states, median retention was 98.79% for the section-count plan and 99.00% for the length-aware plan. The length-aware plan had a higher P5 (87.10% versus 84.66%) but a lower minimum (11.16% versus 22.65%)."
(Page 33, Lines 709–712)

Figure B2 in the separate Appendix shows the full distributions, and Table B5 examines how retention varies with the number and exposed length of selected road sections. We address each of your seven comments below.

## Comment 1

The text says "the earthquake sequence beginning on 28 July 2026." Is this a hypothetical scenario, a typo, or an event that occurred after submission?

**Response:**
Thank you for raising this question. The earthquake was an actual event that occurred before our original submission to *Reliability Engineering & System Safety*. The date is correct. We have revised the Abstract and the Study Area and Event-Specific Scope section to clarify the distinction between the observed earthquake and the modeled road disruption scenarios. The revised passages read as follows:

"We assess conditional service reliability and fire-base criticality in Kumamoto Prefecture, Japan, under road disruption scenarios following the 28 July 2026 Kumamoto earthquake."
(Page 1, Lines 9–11)

"The 2026 Kumamoto earthquake sequence began with a magnitude 7.1 earthquake at 16:27 Japan Standard Time on 28 July 2026 (Fukuoka District Meteorological Observatory, 2026)."
(Pages 9–10, Lines 193–195)

## Comment 2

The paper uses τ = 10 min as the main backup threshold and reports coverage at that threshold, but there is no reference to fire-service standards, response-time studies, or local practice in Kumamoto. Is 10 minutes the local target? Is it a national standard? Is it chosen for comparability with other studies?

**Response:**
Thank you for asking how we chose the 10-minute threshold. We selected it for this analysis. We did not derive it from a Kumamoto service target or a Japanese national standard, nor did we choose it to match another study. As the midpoint of the three travel times we tested, 10 minutes gives us a common basis for comparing access to one fire base with access to a backup base.

The Methods section now explains this choice and defines the two coverage criteria:

"We use 10 minutes, the midpoint of the 5-, 10-, and 15-minute thresholds in our study design, to compare timely access and backup coverage at a common cutoff. This is an analytical choice, not a threshold we adopted from a Kumamoto service target, a Japanese national standard, or a previous study. Timely access requires at least one base within the threshold, whereas backup coverage requires at least two."
(Page 16, Lines 340–345)

We also clarify that we varied the threshold for the coverage comparison only. The consequence model still uses 10 minutes for the backup penalty:

"We vary the time threshold only for the coverage comparison. We count reachable bases on the fixed event road network and estimate timely access over the same 1,000 simulated road states in the formal 3% case. The backup penalty in the consequence model retains the 10-minute threshold."
(Page 19, Lines 398–401)

The Results section now reports population coverage at all three thresholds, distinguishing simulated road failures from the fixed event road network:

"At 5, 10, and 15 minutes, population-weighted coverage in the formal 3% case was 55.74%, 78.04%, and 81.63%, respectively. On the fixed event road network, the corresponding population shares within reach of at least one base were 56.66%, 78.80%, and 82.25%. The shares within reach of at least two bases were 19.90%, 58.60%, and 72.56%."
(Page 30, Lines 631–635)

## Comment 3

Eq. (5) defines a length-dependent closure probability qs(λd) and calibrates λd to a nominal failed-length share d = 3%. Why 3%? Is this based on the event, on a generic fragility curve, or on a sensitivity choice?

**Response:**
Thank you for asking how we chose 3%. We selected it as the intermediate scenario between 1% and 5%, not as an estimate of damage from the Kumamoto earthquake or a value derived from a generic fragility curve. In Equation (5), we set the target share of failed road length and solve for the failure intensity that yields that share in expectation.

The Methods section now explains this distinction immediately before Equation (5):

"We use 3% as the midpoint of the 1%, 3%, and 5% sensitivity levels and reserve 10% for a stress test. The 3% target is a study design choice, not an estimate from earthquake observations or a fragility curve. We calibrate the failure intensity to this target using the total eligible road length before applying the event mask."
(Page 18, Lines 385–388)

The Results section also explains why the 3% target does not imply a further 3% loss of road length. Some simulated failures affect roads already excluded under the event scenario:

"Under the independent 3% scenario, 22.96% of the expected failed length overlapped with roads already excluded by the event mask. The expected additional loss was therefore 2.31% of the original eligible road length, or 2.83% of the length still available after the exclusions (Appendix Table B1)."
(Page 29, Lines 624–628)

## Comment 4

The paper says spatially clustered failures are one of the three mechanisms, and that clustered failures retained only 80% of the leading bases. But how is the clustering generated? Is it a Gaussian process, a block model, a distance-decay kernel, or a fixed correlation length?

**Response:**
Thank you for asking how we generate spatially clustered failures. We use a Gaussian block model. Road sections in the same square share a random component, even if they are far apart within that square. Sections on opposite sides of a grid boundary have independent scores, even if they are close together. Thus, 5 km is the side length of a block, not a distance over which correlation decays. We chose both the block size and the within-block score correlation of 0.70 for the stress test.

The Methods section now explains how we generate these scores while preserving each road section’s marginal failure probability:

"We model clustering with a grid of 5 km × 5 km squares in EPSG:6670. Each road section belongs to the square containing its centroid. In each replicate, we draw independent standard normal variables for every square and every section. We multiply the shared square draw by the square root of 0.70 and the section draw by the square root of 0.30, then add them. We apply the standard normal cumulative distribution function to this score and close the section if the result falls below its length-dependent probability in Equation (5). This preserves each section’s marginal failure probability. Within a square, 0.70 is the correlation between scores, not between binary closure indicators. Scores in different squares are independent. The block size and correlation are stress-test assumptions, not estimates from the earthquake."
(Page 20, Lines 408–417)

The reported 80% is the minimum retention across the 30 comparisons for clustered failures. In the least stable comparisons, eight of the ten leading bases on the event road network remained in the top ten. This is not the probability that a given base retains its rank. The subsection on robustness now explains how we select road states and why Appendix Table B1 and Appendix Figure B1b summarize different sets of comparisons:

"For each mechanism at the nominal 3% input, we select ten of 100 simulated states. We select the unused state closest to each successive percentile of population-weighted 10-minute coverage (5th, 15th, …, 95th). For each exposure objective, retention is the fraction of the ten leading bases on the event road network that remain in the top ten in a selected state. Appendix Table B1 reports the minimum across 30 state–objective comparisons per mechanism, whereas Appendix Figure B1b shows the median and range for the population objective alone."
(Pages 25–26, Lines 534–540)

## Comment 5

The abstract says fixed road-restoration plans retained as little as 11% of their event-case benefit in the worst tested state. This is a strong statement about the fragility of static plans under road uncertainty. It deserves a dedicated subsection with the retention distribution across all sampled states, not just the minimum. Please show the full distribution and identify which plan characteristics correlate with low retention.

**Response:**
Thank you for asking how often the fixed plans retain so little benefit and whether their characteristics help explain the lower tail. We now identify the plan in the Abstract, compare the full distributions in a dedicated Results subsection, and examine how retention varies with the number and exposed length of the selected road sections.

The 11% figure is the rounded minimum for one priority plan at one budget. The Abstract now reads:

"At budget 3, the fixed length-aware priority road-restoration plan retained as little as 11% of its event-case benefit."
(Pages 1–2, Lines 23–25)

In the new Results subsection, “Retention of Fixed Road-Restoration Benefits,” we compare the two plans without changing the selected sections between states. The fifth percentile (P5) and the minimum rank the plans differently:

"Across the same 300 simulated road states, median retention was 98.79% for the section-count plan and 99.00% for the length-aware plan. The length-aware plan had a higher P5 (87.10% versus 84.66%) but a lower minimum (11.16% versus 22.65%). This contrast held under all three failure mechanisms (Appendix Figure B2). The same seven states ranked lowest for both plans. In the other 293 states, each plan retained at least 70% of its event-case benefit."
(Page 33, Lines 709–714)

Figure B2 in the separate Appendix shows the full cumulative distributions and enlarges the lower tail so that readers can see where the two plans diverge:

"Each column compares both plans in the same 100 states under one failure mechanism at the nominal 3% input. The lower row enlarges the lowest 10% of each distribution. Labels mark the minima."
(Page 8, Lines 19–21)

To examine plan characteristics, we compare 15 distinct plans across budget levels 1–5. The Spearman correlations of P5 with section count and total event-exposed length are 0.026 and −0.307 overall. Among the seven priority plans, more sections and greater exposed length are associated with lower P5 (−0.655 and −0.857). Among the eight simple baselines, both associations reverse (0.598 and 0.395). Table B5 in the separate Appendix reports the correlations for both P5 and median retention and explains how we handle repeated plans:

"We exclude the two empty plans at length budget level 1 and count identical sets of sections only once across levels 1–5. We use linear interpolation for P5 and average ranks for ties. Plans share sections and road states, so the correlations describe these plans only."
(Page 15, Lines 19–21)

The Discussion illustrates why section count alone is a poor guide to low retention:

"For example, the two single-section baseline plans had a P5 of zero despite median retention of 100%, whereas the single-section priority plan had a P5 of 92.99%. Because the 15 plans drew on only eight sections, these associations do not establish that restoring more or longer sections improves reliability."
(Page 37, Lines 803–807)

## Comment 6

The paper does not report the number of populated 125 m cells, the number of road sections, or the number of candidate staging and water-support actions. Without these, the reviewer cannot judge the computational scale or the granularity of the results.Please add a table of data counts in the manuscript.

**Response:**
Thank you for asking us to report the scale of the network and the number of choices available for each intervention. We report the counts in Table 1 at the start of the Tables section and cite it in Data Sources and Units of Analysis. It distinguishes the 62,945 populated 125 m cells from the 390,234 routable edges and 343,844 junction-to-junction road sections. Edges carry travel times, whereas sections are the units of simulated closure and restoration. The model uses 81 eligible response bases. Before budget selection, both rules can choose among 35 staging sites, 25 water-support centers and 16 road sections for restoration.

"Table 1 summarizes the analysis units and the candidate actions available to both selection rules before a budget is applied."
(Page 11, Lines 236–237)

The table note explains how screening narrows these choices:

"Note: Network counts precede event exclusions. Candidate counts refer to the choices available to both selection rules before applying a budget. Screening retains 35 of 4,645 network-eligible sites from 6,105 records and 25 centers from 2,985 populated cells in Minami Ward. Of 24 shortlisted road sections, 16 reduce modeled loss when restored individually."
(Page 48, Lines 4–6)

The number of candidates is distinct from the number selected under a given budget. The Methods and Results clarify the common evaluation objective and the limits of budget comparisons:

"We evaluate every strategy under the population objective."
(Page 23, Line 484)

"Table 6 provides the paired benefits and clarifies that budget units are comparable only within action class."
(Page 32, Lines 680–681)

We also distinguish the scale of the cell-level analysis from the municipal reporting units:

"Table 4 shows that these deficits coexist with substantial municipal differences in population exposure and aggregate conditional consequence."
(Page 29, Lines 608–610)

Tables 2–6 follow the order of their first citations in the text:

"Table 2. Scenario definitions and interpretation boundaries"
(Page 49, Line 7)

"Table 3. Priority critical-facility screening summary"
(Page 50, Line 2)

"Table 4. Municipality fire consequence and accessibility summary"
(Page 51, Line 2)

"Table 5. Fire-base leave-one-out criticality"
(Page 53, Line 2)

"Table 6. Intervention performance by budget (staging assumes external reinforcement)"
(Page 54, Line 2)

## Comment 7

The abstract reports coverage values for Amakusa, Kamiamakusa, Minamata, and Kumamoto City wards, but the main text does not explain why these particular municipalities are highlighted.

**Response:**
Thank you for pointing out that we did not explain our choice of examples. The revised Abstract, Results, and Discussion clarify that we highlight Amakusa, Kamiamakusa, and Minamata because they have the largest numbers of residents outside modeled 10-minute driving coverage, not the lowest coverage rates. This comparison is post hoc. We include all five wards of Kumamoto City to show the full range of urban coverage within the city.

The Abstract now states:

"Under the event-specific road scenario, the three cities with the largest uncovered populations had 10-minute coverage of 20.1% (Amakusa), 4.7% (Kamiamakusa), and 1.6% (Minamata), versus 83.5–99.8% across Kumamoto City’s five wards."
(Page 1, Lines 16–19)

The Results explain how we selected the examples and report their share of the prefecture’s population beyond the threshold:

"For a post hoc comparison, we ranked the 49 reporting units by the number of residents outside modeled 10-minute driving coverage under the event-specific road scenario. The three largest counts were in Amakusa City (60,594), Kamiamakusa City (23,359), and Minamata City (23,160). Together, these cities accounted for 107,113 of the 368,580 residents beyond the threshold in the prefecture (29.1%). We included all five wards of Kumamoto City as an urban comparison to show the full range of coverage within the city."
(Page 29, Lines 612–618)

The Discussion illustrates why the distinction between counts and rates matters:

"The three cities had the largest numbers of residents beyond a 10-minute drive, not the lowest coverage rates. For example, Amakusa had a higher coverage rate than Minamata, yet more than twice as many residents lived beyond the threshold in Amakusa."
(Page 38, Lines 821–824)

# Reviewer 3

## Comment 1

This paper proposes a conditional reliability framework for post-earthquake firefighting in Kumamoto, linking population cells to fire bases and integrating consequence weighting, road accessibility, leave-one-out base criticality, and within-class intervention evaluation. The topic fits the journal. However, the contribution to "conditional reliability assessment" is insufficient: intervention budgets are comparable only within class, absolute benefits are small, some comparisons show almost no difference, and verification and uncertainty reporting are inadequate. Revision and re-review are required.

**Response:**
Thank you for asking us to clarify what this assessment contributes and whether the differences between plans matter in practice. We agree that a higher modeled benefit alone does not establish a meaningful operational advantage.

**Contribution to conditional reliability assessment.** The revised Introduction and Figure 1 distinguish three questions. How often can a base reach a neighborhood within ten minutes under the assumed road failures? How much does modeled loss increase when one base becomes unavailable? How much of a fixed repair plan’s benefit remains when additional roads fail? Only the first measure is a probability. Our contribution is to show why the other two questions require separate tests, not to propose a new probability estimator.

For example, the median rank correlation for fire bases was 0.998 across 90 comparisons. Yet the fixed length-aware priority plan at budget level 3 retained a median of 99.00% of its event-case benefit across 300 simulated road states and only 11.16% in the worst tested state. These are separate comparisons, not a test of whether rank changes predict plan performance. The Conclusion explains the implication:

"Stable fire-base rankings do not tell planners how much benefit a fixed restoration plan will retain. That requires testing the same plan under additional road failures."
(Page 42, Lines 911–913)

**Size and consistency of the gains.** We compare plans within the same intervention class and budget definition. The budgets do not represent a common monetary cost, so we cannot rank different resource types by cost-effectiveness. The Abstract reports all feasible comparisons, including ties and the slight advantage of the baseline under the road-length budget at level 5:

"Of 19 feasible comparisons, 15 favored priority plans, three tied, and one favored the baseline."
(Page 1, Lines 20–21)

Table 6 distinguishes the total reduction in modeled loss from the additional reduction relative to the baseline. At budget level 3, the priority staging plan reduced loss by 1.009%, but its advantage over the baseline was only 0.002590 percentage points. For restoration under a section-count budget, the corresponding advantage was 0.077805 percentage points. The Discussion explains how often these differences persisted when the plans were held fixed:

"At budget level 3, the two staging plans share two of their three sites. Staging reduces loss under both rules, but the slight advantage of the priority plan in the event case reverses in 26% of simulated states. For section-count restoration, the advantage is small in absolute terms but persists in 294 of 300 states."
(Page 34, Lines 734–737)

**Verification and uncertainty.** We compared the modeled exclusions with ten independently documented closures. Only 33.9% of the mapped closure length aligned exclusively with roads the model excluded, while 64.0% aligned exclusively with roads it retained. This limited agreement supports treating the road scenario as a stress test rather than a reconstruction. The Discussion identifies a further limit:

"We also lack paired departure and arrival records for individual fire-engine trips and therefore cannot assess travel-time errors."
(Page 40, Lines 868–870)

We also clarify why the base-removal measure captures access and backup coverage rather than the ability to suppress a fire during a water outage:

"The additive water term in Equation 6 is identical with and without the base and cancels when we subtract the two system losses."
(Page 22, Lines 467–468)

The paired comparisons in Table B4 and the retention distributions in Figure B2 of the separate Appendix describe variation across the specified road scenarios. They do not estimate how often those scenarios occur. We therefore use the results to identify where planners should verify access, backup options, and proposed repairs before committing resources.

## Comment 2

The Introduction states that no new sampling algorithm is introduced and no claim of first integration is made. This is commendable, but the contribution remains unclear: the three outputs are closer to an applied framework combination than a reliability methodological advance. The authors should clarify which outputs are reliability-relevant and what they contribute to conditional reliability under road disruption.

**Response:**
Thank you for asking how the three outputs advance conditional reliability assessment. The revised Abstract, Introduction, Discussion, and Conclusion explain the contribution in terms of three distinct comparisons under road disruption. Only the first output is a probability: it measures how often at least one eligible fire base can reach a populated cell within 10 minutes under the assumed road failures. The second measures the increase in system loss after we remove one base and reroute from the remaining bases. The third measures how much of a fixed restoration plan’s original benefit remains when additional roads fail.

The distinction matters for planning. A ranking can identify bases that are difficult to replace, but it cannot tell planners whether repairing a particular set of road sections will still reduce loss. We test that decision directly by keeping the selected sections fixed and comparing system loss with and without restoration in each road state. We do not claim a new sampling method or infer a state-by-state relationship between changes in rank and changes in benefit.

The Abstract summarizes the three outputs:

"The assessment distinguishes the probability of timely access, added loss from base removal, and benefit retained by fixed restoration plans."
(Page 2, Lines 25–26)

The Introduction explains what we hold fixed and what we compare:

"The three outputs distinguish service reliability, fire-base criticality, and the robustness of a fixed restoration plan. First, for each populated cell, we estimate the probability that at least one eligible fire base can reach it within 10 minutes under the assumed road failures. We interpret this probability alongside conditional fire consequence because even a neighborhood with reliable access can face severe consequences if a fire occurs. Second, we hold the road state and exposure objective fixed, remove one fire base at a time, and reroute from the remaining bases. The resulting increase in system loss measures dependence on the removed base. Third, we compare interventions against within-class baselines and then test fixed road-restoration plans without re-optimization. In each road state, we compare system loss with and without restoration of the same road sections and express the reduction as a share of the plan’s event-case benefit."
(Pages 8–9, Lines 163–173)

The Discussion distinguishes the two sets of comparisons and limits the inference we draw from them:

"Stable fire-base rankings alone cannot establish whether a fixed restoration plan will retain its benefit. Across 90 comparisons with the event-road rankings, the median Spearman correlation was 0.998. These comparisons cover 30 selected road states and three exposure objectives. Across 300 simulated road states, the length-aware priority plan at budget level 3 retained a median of 99.00% of its event-case benefit and a minimum of 11.16%. The ranking describes which bases are hardest to replace, whereas retention measures how much of the loss reduction from a particular set of repairs persists. These summaries do not test whether changes in rank predict changes in benefit within individual states."
(Pages 34–35, Lines 742–750)

The Discussion now compares our analysis with our earlier study of two-stage emergency medical access in Kumamoto (Li & Managi, 2026c). The two studies share a road-failure mechanism but address different decisions:

"Our earlier Kumamoto study used length-dependent road failures to assess ambulance travel from base to patient and from patient to hospital. Here, we retain the length-dependent failure mechanism but evaluate how removing each fire base changes modeled fire consequences, accounting for local spread susceptibility and exposure. We also measure how much of a fixed intervention plan’s benefit persists across road states."
(Page 35, Lines 757–762)

The Conclusion states the implication for planning:

"Stable fire-base rankings do not tell planners how much benefit a fixed restoration plan will retain. That requires testing the same plan under additional road failures."
(Page 42, Lines 911–913)

## Comment 3

The Introduction says "incomplete post-disaster information can itself be modeled," but then states that the paper does not infer hidden states and instead makes scenario assumptions explicit. These statements cancel out the "modeling incomplete information" selling point; the paper performs scenario assumption, not information inference. The authors should clarify what the "conditional planning" pathway offers that partial node-state inference methods such as Zhu et al. (2025) cannot.

**Response:**
Thank you for pointing out that our original wording conflated state inference with scenario analysis. We now distinguish the question addressed by Zhu et al. (2025), which is what partial observations tell us about the current network state, from our planning question: how much of a fixed restoration plan’s benefit remains if other roads fail? A network state estimate can inform that comparison, but it does not by itself quantify the benefit of restoration. We compare outcomes with and without the same intervention in each simulated state and express the reduction relative to the plan’s benefit in the event-specific road scenario. We clarify that these scenarios are assumptions, not posterior estimates, and that the two approaches are complementary.

"When post-disaster observations are incomplete, estimating the current network state and evaluating a plan under assumed network states are distinct tasks."
(Page 5, Lines 88–89)

"Zhu et al. (2025) use a probabilistic graphical model and belief propagation to assess infrastructure states from observations of a subset of nodes. Our analysis does not infer hidden operational states from partial observations. Instead, we specify how roads may fail and ask which neighborhoods lose timely access, which fire bases are difficult to replace, and how much benefit a fixed road restoration plan retains. This is a conditional planning task that complements state assessment rather than replacing it."
(Page 5, Lines 89–95)

"A network state estimate alone does not tell a planner how much benefit the same road restoration plan retains if other roads fail. We hold the selected sections fixed and compare modeled consequence with and without restoration in each simulated state. We express the resulting reduction as a share of the gain from the same plan under the event-specific road scenario."
(Page 37, Lines 793–797)

"Planners can use these comparisons before field reports establish which roads are passable. The simulated states do not represent posterior estimates of road conditions given those reports."
(Page 41, Lines 897–899)

## Comment 4

Core concepts such as "conditional service reliability," "fire-base criticality," and "within-class baselines" should be clearly defined.

**Response:**
Thank you for asking us to define these terms. The revised Introduction distinguishes the probability of timely access across simulated road states from the increase in system loss when one base is removed in a fixed state. It also distinguishes the rule used to select comparison actions from the pre-intervention loss used to measure their benefit.

"In the present application, conditional service reliability is the probability that at least one available fire base can reach a populated cell within the travel-time threshold (10 minutes in the main analysis). We estimate it as the fraction of simulated road states that meet this criterion, given the event-specific road restrictions, the available bases, and the assumed failure mechanism and severity."
(Page 4, Lines 64–68)

"We define fire-base criticality as the increase in system loss after removing one base and rerouting from the remaining bases. For a fixed road state and exposure objective, this increase is deterministic. We divide it by the sum of the losses from all single-base removals to obtain the base's share."
(Page 7, Lines 128–131)

"A within-class baseline is a simple rule that selects actions from the same candidate pool as the consequence-based rule, subject to the same budget limit. We measure the benefit of both selections relative to the same pre-intervention loss."
(Pages 7–8, Lines 147–150)

## Comment 5

"Data Sources and Units of Analysis" only lists data types without explaining how data were obtained or processed, so readers cannot judge the reasonableness of sources and processing. This should be improved.

**Response:**
Thank you for pointing out that the original inventory did not explain how we obtained or processed the data. “Data Sources and Units of Analysis” now identifies the sources and explains how we assign data to grid cells. After Equation (2), we describe how we measure building spacing and convert road lengths to estimated firebreak areas. After Equation (4), we give the assumed speeds by road class and width and explain how we handle cells without a network connection. After Equation (6), we explain which facilities qualify as fire bases.

"We downloaded 100 m urban land-use grids (2021, L03-b-u) and urban planning data (2024, A55) from the National Land Numerical Information portal of Japan’s Ministry of Land, Infrastructure, Transport and Tourism (MLIT). We merged the files by layer and used EPSG:6670 for area and distance calculations."
(Page 10, Lines 210–214)

"We use each cell’s census disclosure group code to assign the group’s share of residents aged 65 or older. We count only facility points with nonmissing identifiers and coordinates that fall within each cell."
(Page 11, Lines 220–222)

"For the five road width classes (<3, 3 to <5.5, 5.5 to <13, 13 to <19.5, and ≥19.5 m), we use representative widths of 2, 4.25, 9.25, 16.25, and 22 m, respectively. We use 4 m for roads of unknown width."
(Page 14, Lines 292–294)

"We use 20 km/h below 3 m and 30 km/h from 3 to under 5.5 m, except that roads classified as “Other” use 20 km/h at all widths. At widths of 5.5 m or more, we use 30 km/h for municipal roads, 40 km/h for prefectural roads, and 50 km/h for national highways. For expressways in the three widest classes, speeds increase with width from 50 to 60 to 80 km/h. The two municipal edges of unknown width use 20 km/h."
(Page 17, Lines 350–354)

"The 2012 roster contains 94 fire-service facility records. We exclude 13 headquarters records, 12 of which share a location with a retained base. All 81 retained bases (25 fire stations and 56 branches or outposts) have accepted network connections. Their inclusion does not establish operational availability in July 2026."
(Page 22, Lines 456–459)

## Comment 6

A framework diagram or flowchart should be added to Methods to show how the three research questions and contributions map to and are realized by the Methods.

**Response:**
Thank you for suggesting a clearer link between the research questions and the methods. We redesigned Figure 1 as a flowchart with one branch for each research question. The first branch shows how we assess service reliability by mapping modeled fire consequences alongside the probability of reaching each neighborhood within a 10-minute drive. The second shows how we assess fire-base criticality by removing one base at a time and measuring the increase in system loss. The third shows how we assess decision robustness by comparing interventions within each class and testing how much benefit a fixed road-repair plan retains under additional closures.

The Methods subsection “Analytical Framework and Scenario Design” directs readers to the flowchart (Page 12, Lines 240–241). The revised figure appears under the following caption:

"Figure 1. Integrated fire consequence and response-system dependence framework"
(Page 43, Line 4)

## Comment 7

Key parameters lack sources or calibration explanations: the 10-minute threshold, 3% nominal failed-length share, 1,000 replicates, equal αk weighting, and λA/λW values. How are λA/λW dimensions and ranges determined, and are they covered by sensitivity analysis? Trade-offs among the three exposure objectives (population/vulnerability/facility) and cross-objective consistency are also unaddressed. In "Intervention Priorities and Protection Gains," at budget level 3, staging is 1.009% vs 1.007% and road restoration is 0.105% vs 0.027%; the former shows almost no substantive difference, while the latter has a very small absolute gain. The statement that budget units are "comparable only within action class" limits cross-resource ranking and may cause the abstract phrase "prioritized actions matched or exceeded baselines" to be overinterpreted. Effect-size uncertainty, multiple budget levels, and baseline selection rationale should be reported.

**Response:**
Thank you for asking us to distinguish the size of a gain from its consistency across road conditions. The revised Methods explain the parameter choices and comparison rules, the Results compare the three exposure objectives, and the Discussion and separate Appendix examine when the priority plans outperform their baselines.

We chose 10 minutes as the midpoint of the 5-, 10-, and 15-minute cutoffs, not as a service standard. The cutoff determines which bases count toward backup coverage. The accessibility penalty uses a separate time cap:

"We give capped travel time and inverse redundancy a weight of 0.5 each. We cap travel time at 30 minutes, so unreachable cells and trips of 30 minutes or more receive the same maximum time penalty."
(Page 16, Lines 338–340)

We chose 3% as the middle of the 1%, 3%, and 5% scenarios, not as an observed failure rate. The hazard-weighted scenario changes how we distribute that expected loss across sections:

"In the hazard-weighted scenario, we multiply the failure intensity in Equation (5) by 2.5 for sections with positive length inside the event mask and by 1 for all other sections. At each severity, we recalibrate the common intensity to preserve the target expected fraction of failed road length before applying the mask. The multiplier is a stress-test assumption, not a probability ratio."
(Pages 19–20, Lines 403–407)

We checked the stability of the 1,000-replicate estimates against the preceding checkpoint:

"We use 1,000 replicates for the formal reliability estimate and assess whether this number is sufficient by comparing successive estimates of 10-minute coverage. From 750 to 1,000 replicates, the mean absolute change in cell-level timely-access probability is 0.0009 and the maximum is 0.0217 (Appendix Table B1)."
(Page 26, Lines 540–544)

For spread susceptibility, we explain why we use equal weights and how we test that assumption:

"We give each of the four components a weight of 0.25 because we have no calibrated basis for giving one more weight than another. We omit each component in turn and average the remaining three to assess sensitivity (Appendix Table B1)."
(Page 13, Lines 279–281)

Both penalty multipliers are nonnegative and dimensionless. Setting each to 1 gives a unit increase in either penalty the same weight. We test the accessibility multiplier directly, but the water sensitivity test has a narrower scope:

"With no water penalty, we test accessibility multipliers of 0.5 and 1.5, 50% below and above the reference value (Appendix Table B1). With both multipliers fixed at 1, we vary the water penalty from 0 to 0.5 to 1 in Minami Ward (Appendix Table B2). This varies the water term, not the water multiplier independently."
(Pages 21–22, Lines 451–454)

Across the 81 bases on the event road network, pairwise Spearman correlations range from 0.924 to 0.990. The Results show why this overall agreement does not make the objectives interchangeable when selecting a short list:

"The population and older-population vulnerability lists share nine of their ten leading bases. The critical-facility list shares five bases with the vulnerability list. A population-only selection includes six of the ten leading bases for critical facilities and misses four."
(Pages 30–31, Lines 651–654)

The intervention analysis uses the population objective. Within each comparison, the two plans face the same candidates and budget ceiling, although they may use different amounts of the length budget. The priority rule uses greedy selection, which does not guarantee a global optimum. The Methods explain the choice of baselines:

"We compare staging and water support with population-based selection to test whether the consequence score adds value beyond resident counts. The road baseline represents transport priorities: it ranks sections by road class, emergency-route status, and bridge screening."
(Page 25, Lines 517–521)

Both water-support plans use the same candidate centers and coverage rule. Removing the modeled penalty does not imply that water pressure was restored:

"We rank cells in Minami Ward by decreasing combined-stress consequence and retain 25 candidate centers at least 1.2 km apart. For cells with centroids in the ward and within 1 km of a selected center, we reduce the water penalty from 1 to 0. We count cells in overlapping areas only once."
(Page 24, Lines 507–511)

Table B4 in the separate Appendix compares fixed plans at budget levels 1–5 in the same 300 road states, 100 per failure mechanism at the nominal 3% input. It reports the median, 5th and 95th percentiles, and counts of positive, zero and negative differences. The table note identifies the four comparisons that yield zero differences throughout. The Appendix defines the contrast as follows:

"For each state, we subtract the baseline plan’s reduction in system loss from the priority plan’s reduction. We divide by the pre-intervention loss in that state and multiply by 100 to express the difference in percentage points. Both plans use the population objective. Table B4 gives equal weight to each state. Its percentiles describe variation across the specified scenarios, not confidence intervals or estimates of how often those conditions occur."
(Page 5, Lines 82–87)

At level 3, the median additional reduction is only 0.00259 percentage points for staging (5th–95th percentiles: −0.01148 to 0.02868) and 0.07690 percentage points for section-count restoration (0.06626 to 0.08161). The Discussion explains the difference in consistency:

"At budget level 3, the two staging plans share two of their three sites. Staging reduces loss under both rules, but the slight advantage of the priority plan in the event case reverses in 26% of simulated states. For section-count restoration, the advantage is small in absolute terms but persists in 294 of 300 states."
(Page 34, Lines 734–737)

We agree that the phrase “matched or exceeded” in the Abstract is too broad. Under the length budget at level 5, the priority plan falls short of the baseline in 178 of 300 states, although the median difference is only −0.00002 percentage points. For water support, fixed service areas make the absolute gain invariant to road failures in the model; the narrow range does not demonstrate reliable delivery. These comparisons support neither a uniform advantage across budgets nor a ranking of resource types by cost-effectiveness.
