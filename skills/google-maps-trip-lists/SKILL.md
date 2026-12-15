---
name: google-maps-trip-lists
description: Plan trips with Google Maps, research and route places, or batch-save supplied or curated pins into new or existing Google Maps lists. Use for travel maps, itinerary pins, Save to Maps links, and Google Maps list updates across destinations.
---

# Google Maps trip lists

## Adapt to the request

- Support research only, route planning, links only, saving a supplied set, or the whole workflow. Skip unrequested work. Preserve supplied places when asked to save them. A request for advice alone does not authorize account edits.
- Use current trip details and relevant user preferences. Adapt to dates, arrival and departure windows, bases, included meals, group needs, interests, budget, mobility, transport, pace and season. Do not carry over a previous trip's hotel, dietary constraints, distances, cuisine, quotas or dates. Ask only about consequential unresolved choices.
- Honor list names and grouping by trip, city, day or theme. Default to one private list named for the trip when saving is requested and the scope is clear. A batch boundary never determines list structure. Keep multi-city stops associated with their correct base and country.

## Research and route as needed

Discover live Google Maps MCP capabilities and follow current connector instructions and any available maps-travel guidance. Respect geographic limits, including the outside-China restriction where applicable. For unsupported regions use an allowed alternative for research only if consistent with the request. Explain gaps. Never request keys, enable billing or assume Pro enables every service.

- Search with search_text, using extended_details when supported and useful. Read the summary as well as place records. Select varied options scaled to the time available. Check branch, locality, current operation, regular hours versus holiday uncertainty and practical access points. Distinguish review summaries from individual dated reviews, typical spend from item prices and suggested orders from documented dishes. Do not infer repeated complaints or certification.
- Use exact place IDs for bases, stops and entrances. Use compute_routes for key journeys in the requested mode. If available and economical, use route_matrix for comparisons and check each pair's status. Never label a search result's proximity estimate as travel from the hotel. Group visits by geography and timing, allowing for transfers and closures.
- Minimize metered calls. Avoid automatic retries and fan-out. Respect attribution and storage limits. Keep Maps results out of files, logs and persistent memory. Cite Google Maps with returned placeUrl links immediately beside supported recommendations and preserve third-party credits, route attributions and warnings.

## Prepare pins

1. Match names with locality and country or use supported single-place Maps URLs. Resolve via resolve_names with the destination's two-letter region or resolve_maps_urls. Split by intended list and region, then into batches of at most 20 or the current smaller limit.
2. Check results in order against intended branches and known IDs. Deduplicate by place ID within each target across batches. Preserve distinct entrances when useful. Check lower-confidence matches independently. Hold unresolved items out and report them. If a batch includes a wrong match, resolve the corrected set afresh.
3. Use each returned saveToMapsUrl verbatim. Never reconstruct, combine or shorten it. Resolution prepares a shortlist only. For links-only requests or unavailable browser control, provide labelled links with counts and intended list names. Clearly state what remains unsaved.

## Save and verify

When the user authorizes saving and browser use is permitted, use the signed-in Google Maps UI for account actions the MCP cannot perform. Respect any user-only steps. Never treat a previous trip's authorization as permission for a new one.

1. Check Saved for the target, privacy and starting count. Reuse the intended private list. Resolve any ambiguous account, duplicate names or shared destination before changing it. Never change sharing, remove existing saves or create duplicate lists. For updates inspect current membership and skip known matches.
2. Open the exact batch link in a new browser tab. A signed-in Chrome window via native computer control can work when browser integration is unavailable. Inspect the rendered shortlist and count. Use **Select all** only for a fully intended batch, then **Save**. Choose the existing list or **New list**, enter the exact name and **Create** for the first batch only. Check confirmation and privacy before continuing. Use the same list for subsequent batches in that group.
3. If bulk controls are absent, use individual place saves when practical and authorized. If login or a manual step is required, hand off only that step. After a timeout or interruption inspect Saved before resuming. Never blindly replay a batch.
4. Verify the final list in Saved by name, visibility and count. Reconcile against the starting count plus unique additions, checking membership for overlap or discrepancies. Stop on unexpected visibility or unresolved mismatches. Report verified totals separately from newly added, already present, failed and unverified items as applicable. Leave the list open when useful. Never enable sharing just to obtain a link.
