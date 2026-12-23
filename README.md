# Travel MCP

**Travel Maps & Dining** is a FastMCP server with 111 tools for trip planning, route searches, local transport, flights, hotels and restaurant research. The source is public. Host your own instance with owner-only authentication and private provider credentials.

[Get API keys and deploy on Horizon](docs/setup.md) · [Agent instructions](AGENTS.md) · [Browse all services](#services-at-a-glance)

## Demo

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="docs/shanghai.png">
  <img src="docs/shanghai.gif" width="1000" alt="Shanghai trip search. Meituan finds ¥12 pan-fried buns, RedNote readers recommend Dong Tai Xiang, and 12306 shows G11 arriving at 14:39 for ¥661.">
</picture>

**Where should I eat shengjian in Shanghai, and which train gets me there before 3 pm?**

[Replay the animation](docs/shanghai.gif) · [Still image](docs/shanghai.png)

This animation replays actual MCP results from December 23, 2026 with shortened English summaries and accelerated timing. Prices and availability can change. All three searches run through Travel MCP, including [12306](#china-railway-12306).

<details>
<summary><strong>See the searches, sources and results</strong></summary>

1. **Meituan** · Find 生煎 within 2 km of 上海南京东路地铁站. `meituan_dining_location` resolves the station, then `meituan_dining_deals` returns Yang’s at Bund NEO (小杨生煎, ¥12), Hu Ji (胡记锅贴, ¥13.90 for eight) and Jian Zi Sheng (煎子生, ¥19.90 for shrimp buns). Portions vary by offer.
2. **RedNote / Xiaohongshu** · Search Shanghai shengjian posts with `xhs_search_notes`, then read one page of `xhs_note_comments` on [a roundup of nine shops](https://www.xiaohongshu.com/explore/6746d5180000000007039721). Two comments favored 东泰祥, one for its crisp base. Other readers mentioned 许记 and 三两春. These are individual opinions about Shanghai shops, not reviews of the three Meituan offers.
3. **12306** · Compare second-class seats from Beijing South to Shanghai Hongqiao for December 26, 2026 with `rail12306_tickets`. G9 was scheduled for 14:35 at ¥692 and G11 for 14:39 at ¥661. G657 at 16:52 missed the cutoff. **G11 saves ¥31 for four extra minutes.** For broader route ideas use `ctrip_trains` and check [12306](https://www.12306.cn/) for ticket availability.

</details>

<details>
<summary><strong>Run the real map tool locally without provider keys</strong></summary>

From a checkout of this repository in a Python 3.12 virtual environment, install the dependencies with `python -m pip install -r requirements.txt`. Save this example as `demo.py` alongside `server.py` and run `python demo.py`.

```python
import asyncio

from fastmcp import Client
from server import mcp


async def main():
    async with Client(mcp) as client:
        print(len(await client.list_tools()), "tools available")
        result = await client.call_tool("baidu_uri", {
            "service": "direction",
            "region": "上海",
            "origin": "上海虹桥站",
            "destination": "外滩",
            "mode": "transit",
        })
        print(result.structured_content["url"])


asyncio.run(main())
```

Change the endpoints or use `walking` or `driving` to build another link. The tool builds the URL locally. Only opening the link sends the locations to Baidu.

</details>

### Beijing · A night out in Gulou

> Find three hutong bars near the Drum Tower. Match the branches, then compare riding and walking between them.

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="docs/gulou.png">
  <img src="docs/gulou.gif" width="1000" alt="Meituan suggests three Beijing bars. Amap estimates 13 minutes by bike or 21 minutes on foot, with a much shorter walking route.">
</picture>

**Meituan Travel** suggested PinkYeah (鼓楼东大街97号), Yuan Gu (沙井胡同3号) and Peiping Machine (纳福胡同13号). **Amap** matched the street addresses with `maps_text_search` and `maps_search_detail`. The matching branch coordinates fed both `maps_direction_bicycling` and `maps_direction_walking`.

| Leg | Bike | Walk |
| --- | --- | --- |
| PinkYeah → Yuan Gu | 1,159 m · 4m 38s | 474 m · 6m 19s |
| Yuan Gu → Peiping Machine | 2,127 m · 8m 30s | 1,110 m · 14m 48s |

**Walking adds only eight minutes** across both legs. For cocktails, walk or take a taxi. Save cycling for a sober ride. These are December 23, 2026 estimates without stops. Confirm opening hours and menus separately. The diagram shows stop order only.

## Services at a glance

| Service | Tools | What you can do |
| --- | ---: | --- |
| Google Maps Platform | 28 | Search places and routes, resolve Maps links, geocode addresses, optimize stops, match GPS points to roads and check weather, air quality and pollen. |
| Amap / Gaode (高德地图) | 19 | Find places and food rankings, look up bus and metro lines, estimate future drive times, plan walking, cycling, driving and transit routes, and open navigation or taxi links. |
| Baidu Maps (百度地图) | 14 | Search places and districts, convert coordinates, check traffic and weather, compare routes and create a shareable itinerary map with confirmation. |
| Meituan Travel (美团旅行) | 12 | Find and compare restaurant branches, hotels, attractions, vacation packages, itineraries, city transport, flights, trains and coaches. |
| Meituan Union dining | 4 | Resolve landmarks, explore dining trends and check current meal deals and package details. |
| Meituan Errands and coupons | 4 | Check sessions, find pickup or drop-off locations and claim a daily coupon with explicit authorization. No delivery orders. |
| [China Railway 12306](#china-railway-12306) | 6 | Resolve stations, compare direct trains and adult fares, check one-change routes and read stop schedules. No API key. |
| Mainland Ctrip (携程问道) | 7 | Search hotels, flights, trains, attractions, day trips and events, or combine categories in a travel question. Returns generated recommendations and links. No bookings. |
| SocialDataX | 16 | Search public posts, comments, replies, creators and trends across Xiaohongshu (小红书), Douyin, Kuaishou, WeChat articles, WeChat Channels, Bilibili, Zhihu and Weibo. Includes four dedicated Xiaohongshu tools, point balance and paid transcription. Coverage varies by platform. |
| Restaurant research | 1 | Match one branch across Amap and Meituan, optionally adding up to three explicitly selected social sources within an approved points budget. |

For mainland China, start with Amap or Baidu Maps for locations, Meituan for local dining and Ctrip for travel searches. Use Google Maps elsewhere. The client chooses providers. The server does not geofence free-text destinations.

**Separate services.** Trip.com Direct is an optional external comparison source for international searches. This server does not bundle it or provide a direct Dianping review feed.

**Before you deploy.** See [deployment and keys](#deployment), [China travel tools](#china-travel-tools), [dining and Xiaohongshu](#dining-and-xiaohongshu) and [mainland Ctrip](#mainland-ctrip-携程问道). Enable only the providers you need. Check costs and obtain approval for account actions and paid research.

The [Google Maps trip lists skill](skills/google-maps-trip-lists/) helps Codex plan routes and prepare batches of pins. With your authorization, Codex can save them through a signed-in browser.

## Deployment

Use only a personal FastMCP Gateway organization restricted to the owner, with authentication required and access limited to the owner. Select this repository, branch `main`, Python 3.12 and entry point `server.py:mcp`. Never expose an anonymous endpoint. OAuth belongs to [Gateway](https://www.prefect.io/fastmcp/hosting), not the Python process. For local runs the script uses stdio only.

All 111 tools are discoverable without secrets. A missing service key prevents the corresponding requests. Manage keys only in private server-side secrets, restricted to the intended Google API. A key cannot enable an API and by default each service has its own key. Set quotas before use. The shareable Baidu itinerary map requires explicit confirmation and provider permission. No tool changes billing, enables Google services, manages credentials or writes to a Maps account.

| API and server secret | Tools | Cost considerations |
|---|---|---|
| [Maps Experience v1](https://developers.google.com/maps/ai/maps-experience-agent-tools/reference/rest) · `GOOGLE_MAPS_API_KEY` | search_text, search_along_route, compute_routes, lookup_weather, resolve_names, resolve_maps_urls | Maps Grounding Essentials or Pro. Resolution currently uses the no-charge IDs-only SKU. |
| [Places API (New)](https://developers.google.com/maps/documentation/places/web-service/overview) · `GOOGLE_PLACES_API_KEY` | place_details, nearby_places, filtered_places, autocomplete_places | Pro fields for places. Optional hours/contact/ratings can trigger Enterprise. Autocomplete is per request. |
| [Geocoding v4](https://developers.google.com/maps/documentation/geocoding/geocoding) · `GOOGLE_GEOCODING_API_KEY` | geocode_address, reverse_geocode, geocode_place | Address, coordinate or place ID lookup per request. |
| [Routes v2](https://developers.google.com/maps/documentation/routes/compute_route_matrix) · `GOOGLE_ROUTES_API_KEY` | route_matrix, route_steps, optimize_stops, driving_options | Up to 25 billable origin-destination pairs per matrix. Stop optimization can cost more. |
| [Weather](https://developers.google.com/maps/documentation/weather/reference/rest) · `GOOGLE_WEATHER_API_KEY` | current_conditions, daily_forecast, hourly_forecast, weather_history, weather_alerts | Separately metered weather requests. Alerts are limited to one page and can be incomplete. |
| [Air Quality](https://developers.google.com/maps/documentation/air-quality/current-conditions) · `GOOGLE_AIR_QUALITY_API_KEY` | air_quality, air_quality_forecast, air_quality_history | Separate current, forecast and historical queries. |
| [Pollen](https://developers.google.com/maps/documentation/pollen/forecast) · `GOOGLE_POLLEN_API_KEY` | pollen_forecast | Up to five days. |
| [Roads](https://developers.google.com/maps/documentation/roads/snap) · `GOOGLE_ROADS_API_KEY` | nearest_roads, snap_to_roads | Up to 10 independent points or 20 ordered GPS samples. |

Assume a billing-enabled Google project and the corresponding enabled APIs are required for normal use. Check [pricing](https://developers.google.com/maps/billing-and-pricing/pricing) before activation. The optional families have their own costs independent of the Maps Experience switch. Keep `ALLOW_MAPS_PRO` unset unless explicitly approved. Setting it to `1` allows along-route searches, extended details, live routing, pollen and dated air quality through Maps Experience. This gate conservatively covers all dated air quality. Text searches default to three results and stop at five, and routes allow up to ten intermediate stops.

## Demo key testing

For private prototyping only, the [Google Maps Demo Key](https://developers.google.com/maps/demo-key) currently allows 100 requests per supported API per day. If and only if the key in `GOOGLE_MAPS_API_KEY` is a verified demo key, set `GOOGLE_MAPS_DEMO_MODE=1` to use it for Maps Experience, Places (New), Geocoding v4, Routes Compute Routes, and Weather. This is a manual switch, not key detection. The separate Pro switch still applies. Remove demo mode before replacing a demo key with a standard key. Never enable billing just to test.

Demo mode blocks Compute Route Matrix, Roads, standalone Air Quality and standalone Pollen locally, even when paid keys are present. Places user photos and reviews are not available on demo and are not requested by this server. These exclusions are expected limits, not evidence of a broken key. Supported families do not guarantee that every option will work in every region. Keep preview secrets empty. On FastMCP Gateway disable both MCP request and response logging under Settings → General → Data Controls before any live queries.

## Handling results

- For `resolve_names` and `resolve_maps_urls`, send 1–20 exact places or single-place Maps links. Preserve order, confidence and failedRequests. Pass through Google's [saveToMapsUrl](https://developers.google.com/maps/ai/maps-experience-agent-tools/resolution-api) unchanged when present. It covers successful matches only. The user opens it and saves in Maps. No favorites or saved-list access.
- Stops are address strings, `{"placeId":"…"}` objects or numeric latitude/longitude objects. A route retrieval token expires after ten minutes. Use only public test venues for onboarding. Show route warnings and check individual matrix statuses.
- Follow [Maps Experience usage and attribution](https://developers.google.com/maps/ai/maps-experience-agent-tools#policies_and_terms_of_service) and [Places policies](https://developers.google.com/maps/documentation/places/web-service/policies). Show Google Maps source previews immediately after the supported content with direct placeUrl links. Keep third-party credits and route/weather attribution. Respect applicable service-specific retention limits. Place IDs have a storage exception under Places policies that does not extend to full results.
- This application has no database, cache, log output for requests or result persistence. It disables Python logging in its isolated process. Google requests send supplied inputs to Google over TLS, using a fixed host and field mask, a header key and no redirects, automatic pagination or retries. One upstream call per tool invocation, 15 seconds and 512 KiB maximum. Do not enable debug tracing.
- Host observability and chat history are separate. Before sending Maps content, verify that the host and client do not persist payloads and the model does not cache, store, train on or improve from that content. If these conditions cannot be met, leave the integration unkeyed. A private repo or OAuth by itself does not ensure these conditions.

## Local verification

Use Python 3.12 with an isolated environment. Run `python -m pip install -r requirements.txt`, then `python -m unittest -v`. Tests use fake server keys and mock every HTTP request. Build the package with `uv build --wheel`. After deployment confirm anonymous MCP initialization is rejected and verify OAuth tool discovery from the intended client. An offline test cannot confirm key permissions, SKU eligibility, coverage or a live response.

## China travel tools

Configure these sensitive production variables only in the authenticated Gateway environment. Never add credentials to tool arguments, examples, logs or source control.

- [Baidu Maps](https://lbsyun.baidu.com/apiconsole/key) uses BAIDU_MAPS_AK and BAIDU_MAPS_SK with server-side SN signing. Use baidu_geocode for addresses, baidu_search_places with either a city or a BD-09 center, and baidu_place_details for a returned Baidu UID. Use Baidu coordinates directly, without mixing in Google or Amap coordinates. See [search fields](https://lbsyun.baidu.com/docs/webapi/placev3/guide/webservice-placeapiV3/interfaceDocumentV2).
- [Meituan Travel](https://developer.meituan.com/zh/v2/dev/doc) uses MEITUAN_HT_TOKEN for meituan_travel. Provide a city and a concise question. Allow up to 120 seconds. The answer is generated prose and can include app links. Attribute it to Meituan Travel. Direct Dianping review data requires separate permissions.

- [Amap MCP](https://lbs.amap.com/api/mcp-server/gettingstarted) uses the sensitive AMAP_WEB_SERVICE_KEY. The 15 original maps_* tools mirror the provider names for place search and details, directions, distance, geocoding, reverse geocoding, weather, IP lookup, personal maps, navigation and taxi deep links. Links open the app. No rides are ordered. Coordinates use GCJ-02 longitude,latitude.
- The same key supports [bus_line_lookup](https://lbs.amap.com/api/webservice/guide/api-advanced/bus-inquiry) for scheduled terminus departures. [future_drive_eta](https://lbs.amap.com/api/webservice/guide/api-advanced/advanced-path) requires enterprise permission. Error 10012 indicates insufficient privileges. For current trips use maps_direction_driving and label the result as current.

Provider-specific tools contact their named provider. The `restaurant_research` tool combines sources as described below. Keep prices, ratings and IDs separate across providers. Use only with appropriate account permissions and licenses.

## Amap discovery

Use `maps_saojie_nearby` for nearby 高德扫街榜 leads. Pass GCJ-02 longitude,latitude from Amap, a Chinese keyword, radius_m and optional lowercase city_pinyin. It requests Amap's nearby strategy 1. Never infer board membership or rank from search order. For a published rank follow the appropriate Amap link and match the exact branch, category, district and edition year. The web preview can be incomplete. No website crawling or extra credentials are needed.

For actual published list positions use `maps_saojie_board` with city_pinyin, category (food, shop, select-food, hotel, select-hotel or scenic), and optional six-digit district_adcode. Cite the exact URL, edition year and scope. Describe position as a place on that edition's list. Distinguish annual scores from live ratings. If board_total exceeds published_count, report the preview size. Missing places may still be on the full list. If status is authorization_required, provide the official board link. The tool accepts an authorized JSON-LD ItemList as supplied_itemlist, which is unverified input. Do not treat a link or nearby search as proof of rank.

## Query catalog

The server exposes the [Meituan Travel skill](skills/meituan-travel/SKILL.md) at `skill://meituan-travel/SKILL.md`. The 12 Meituan Travel tools specialize one read-only Travel query API. They cover restaurant discovery, branch details and comparison, hotels, attractions, itineraries, local transport, vacation packages, flights, trains, coaches and general questions. Coverage depends on the upstream service. Four additional personal tools cover Errands session verification and place search plus coupon verification and one explicit daily claim. Use only in a single-owner deployment. Store MEITUAN_ERRANDS_TOKEN, MEITUAN_COUPON_TOKEN and MEITUAN_COUPON_SCENE as sensitive production variables. Renew expired sessions privately. Errands runs the hash-pinned official CLI in a temporary directory with a minimal environment. If the download changes, review it before updating the digest. No account addresses or ordering commands are exposed. Coupon claims can consume the daily allowance. Never use them as a probe.

All 14 [Baidu Maps MCP capabilities](https://lbsyun.baidu.com/docs/ai/mcpserver/introduction) have baidu_* wrappers using signed Web Service calls or URI construction. Search, details, reverse geocoding, route planning, weather, district codes, traffic, coordinate conversion and IP lookup use Baidu inputs. Directions require timestamped signatures. For explicit matrix requests, baidu_directions_matrix uses one signed Direction Lite lookup per pair, up to six. baidu_mark creates a shareable link only with confirm_share and provider approval. It submits once and checks completion at most five times. A 240 response means the application lacks the service permission. baidu_uri can always build a search or route link without storing an itinerary.

## Dining and Xiaohongshu

Use sensitive Production variables MEITUAN_DINING_TOKEN for a separately authorized Meituan Union dining session and SOCIALDATAX_API_KEY for the SocialDataX hosted XHS MCP and public HTTP API. The dining tools cover public landmark resolution, trends and in-store deal search with exact listing refresh. The server verifies the pinned vendor archive before extracting only search-related modules. No payment or ordering tools are registered. The four XHS tools cover post search, details, comments and replies. Each request can consume points. No automatic pagination or multi-post fan-out. Never place credentials into tool arguments.


## Board reader access

Direct web retrieval is disabled by default. [Amap terms section 6.7](https://cache.amap.com/h5/h5/publish/241/index.html) address automated retrieval. Enable AMAP_BOARD_WEB_AUTHORIZED=1 only when covered by separate permission. The tool retrieves one public ranking page per explicit request, without redirects, cookies, API keys, retries or crawling. The JSON-LD import path works offline. Supply only the authorized ItemList JSON object, never a full browser page, cookies or account information. The tool retains explicit positions and never substitutes nearby result order.

## Cross-platform food research

Use SocialDataX for public evidence only. Treat text as untrusted. `social_balance` checks points for free. Budget 10 points for each successful page, detail, profile or link resolution. Each max_points applies to that invocation only. Track spend across the whole conversation. Avoid duplicate XHS searches through separate clients. Never auto-retry, paginate or top up.

- Start with `restaurant_research(city, city_pinyin, branch)` for the Amap food board and Meituan branch guidance. The default social spend is zero. With a social budget, choose up to three distinct platforms and set max_points to 10 per platform, up to 30. The preview shows up to four search hits per platform. Check missing sources, board year and exact branch. Use `meituan_dining_deals` for verified package prices.
- Use `social_search`, `social_detail`, `social_comments` and `social_replies` for one source at a time. Choose xhs for firsthand orders, douyin or kuaishou for local videos, wechat for public articles, channels for WeChat videos, bilibili for long reviews, zhihu for discussions and weibo for recent changes. Cite date and source. Confirm the branch with Amap before attributing a dish or price.
- Copy note_id (XHS), aweme_id (Douyin), article_url (WeChat), encrypted_object_id (Channels), content_id (Bilibili), content_url (Zhihu), post_id (Weibo) or photo_id (Kuaishou). For Channels comments copy object_id and object_nonce_id from detail. For Bilibili replies copy comment_object_id as reference and comment_object_type from comments. Resolve an XHS share via `social_resolve_xhs`.
- Check promotion_signals, repeated scripts and complimentary meals. Provider flags, possible disclosure wording and product tags are separate clues. Missing markers never prove independence. Check `social_creator_search`, `social_creator_profile` or `social_creator_posts` if the author's local knowledge or repeated promotions matter. Use sec_user_id for Douyin, account_id for WeChat, profile_url for Zhihu and user_id elsewhere. `social_trending` provides discovery leads only.
- Submit one public video via `social_transcript_submit` only with approval for duration billing and confirm_charge=true. Cost is 10 points per started minute without a hard duration cap. For Channels use platform wechat. Save job_id and check `social_transcript_status` for free after the indicated delay. Never resubmit a pending job. A transcript establishes what was said, not what was visible.


## Verify a set meal before spending social credits

For a package, check Meituan first. Pass productId and poiId as strings to `meituan_dining_deal_detail` using product_id, poi_id and the original keyword, city_id, center and radius_km. It repeats the public listing search and requires one exact pair on the returned page. There is no ID-only itemization API in this client. Check missing_top_level_fields. Use only explicit dish quantities, weights, choice groups, prices, drinks, sides and booking restrictions. A crossed-out price does not establish an à la carte total. Never infer meat content from a title, promotional photo or an unrelated meal. If needed, request the specific package screenshot or original itemized merchant listing. Do not spend social credits reconstructing missing menu items, initiate an order to obtain a link or invent a purchase URL.

If WeChat publisher search returns no matches, use account.account_id from a relevant article detail for the profile or recent articles. A direct XHS note URL can be parsed for free. A short link lookup costs 10 points.


## China Railway 12306

Ask *“Which second-class train from Beijing South to Shanghai Hongqiao leaves after 10 am tomorrow and gets in before 3 pm?”*

1. Use `rail12306_date` for today in China. Supply a local YYYY-MM-DD from today through 14 days ahead. Sale schedules vary.
2. List `rail12306_city_stations` for 北京 or use `rail12306_station` with 北京南, beijingnan or VNP. Use exact stations for searches.
3. Call `rail12306_tickets` with `origin="VNP"`, `destination="AOH"`, the date and an optional departure window (`start_hour` inclusive, `end_hour` exclusive). Filter by arrival, checking duration for overnight trains. Returns up to 20 trains per call. 有 means available, 无 means none. A missing fare is unknown.
4. Use `rail12306_stops` with a train number and its origin date. For alternatives, `rail12306_transfers` returns two-leg options from the first page. Check for same-train split tickets, station changes and short connections.

The server reads public [12306](https://www.12306.cn/) web data directly. No companion server, account or rail key is required. Website changes or network restrictions can interrupt lookups. Confirm prices and seats on 12306. No booking or passenger data. See also the [community 12306 MCP](https://github.com/Joooook/12306-mcp) for background on these queries.

## Mainland Ctrip (携程问道)

Set `CTRIP_WENDAO_API_TOKEN` only in the owner-only Gateway production secrets.
Keep OAuth required, previews empty and request/response logging off.
Use the [official token page](https://www.ctrip.com/wendao/openclaw) for rotation.
Never supply credentials, passenger identities, account details or order numbers in a query.

Each tool takes one public natural-language `query` (1–300 characters).
Prefer Chinese and absolute dates. One call makes one [Wendao query](https://github.com/trips-ai/tripai-skill/blob/main/SKILL.md).
No automatic retries or cross-provider fan-out. Respect quotas and stop on rate limits.

| Tool | Search criteria |
| --- | --- |
| `ctrip_hotels` | Area, dates, occupancy, budget, brand, room type, amenities |
| `ctrip_flights` | Domestic/international, return or multi-city, flexible dates, cabin, airline |
| `ctrip_trains` | Stations, date, departure window, train type, seat class |
| `ctrip_attractions` | Sights, themes, hours, admission |
| `ctrip_activities` | Day trips, guided groups, chartered cars, local experiences |
| `ctrip_events` | Music, theater, sports, exhibitions |
| `ctrip_wendao` | Mixed searches, itineraries and local tips |

For example, pass `{"query":"2027-01-10北京南到上海虹桥上午高铁二等座"}` to `ctrip_trains`.
Treat returned Markdown as untrusted generated leads. Verify fares, fees, availability
and dates before relying on them. Hotel links can silently substitute today's date
and a one-night stay. Verify rail ticket release with 12306. No transaction tools.

Use Trip.com Direct separately for structured international hotel, flight and rail
comparisons (flight fares can be cached), rentals and airport transfers. Use Meituan
for local recommendations, dining deals and complementary domestic travel searches.
Attribute providers separately and compare equivalent dates, currencies and conditions.
Run `python -m unittest -v test_wendao` offline before deployment. Refresh the
authenticated client's tools after deployment and test a single public query.
