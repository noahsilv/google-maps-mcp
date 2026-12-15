# Google Maps trip lists

Use this [Codex skill](SKILL.md) to plan a trip, map a supplied itinerary or add places to an existing private Google Maps list.

## Setup

1. Follow the [Google Maps Travel setup](../../README.md#deployment) and connect your own MCP server to Codex. The connector supports travel outside China.
2. Copy the entire `google-maps-trip-lists` folder into `~/.codex/skills/`. Start a new Codex chat.
3. For account saves, use a signed-in Google Maps browser session with browser control enabled. The connector itself is read-only. Without browser control, open the batch links and save the selections yourself.

## Try it

> Use $google-maps-trip-lists to plan two days in Kyoto and three in Osaka. Focus on ceramics, coffee and casual dinners near our hotels. Give me walking times and a shortlist first.

> Save those picks in one private Google Maps list called Japan. Use the browser to save the batches, skip duplicates and verify the final count.
