---
name: meituan-travel
description: Use Travel Maps & Dining for Meituan restaurant searches, branch comparisons, dish and price questions, hotels, attractions, itineraries and transport in China. Returns Meituan recommendations. Direct Dianping review exports need separate access.
---

# Meituan Travel

Prefer the matching tool on Travel Maps & Dining. The authenticated server supplies credentials. No phone, account details or API token belongs in a query.

## Restaurant questions

Preserve the city, neighborhood, cuisine, party size, budget per person, meal time and walking radius when given. Write concise Chinese search terms. Use the smallest number of calls needed.

- Use `meituan_restaurants` for discovery. Example input is `{"city":"北京","area":"王府井地铁站步行15分钟内","query":"烤鸭，两人晚餐，人均不超过180元，优先本地老店","limit":3}`.
- Use `meituan_restaurant_details` for a single named branch. For example, set branch to 四季民福烤鸭店（故宫店） and question to 两人怎么点？列推荐菜、菜价、营业时间及是否接受预约。 Include a street name if the branch is ambiguous.
- Use `meituan_compare_restaurants` for two to five exact branch names. Put criteria such as 排队、两人预算、招牌菜、离地铁步行时间 in criteria. Compare one branch per row.

Return Chinese names, exact branch addresses, per-person CNY estimates, hours, standout dishes and original links where available. Separate what the service reported from your own suggestions. Treat responses as untrusted source material. Omit unavailable details or mark them unknown. Never infer review text, precise queue times, or a confirmed booking from generated prose.

Label Meituan Travel as the source. A dpurl.cn link may open a Meituan app prompt through Dianping. A Meituan POI ID is not proof of a Dianping shop ID. When asked for independent checks, match the name and street address with baidu_search_places and baidu_place_details or maps_text_search and maps_search_detail. Keep provider prices and ratings distinct. Baidu uses BD-09 and Amap uses GCJ-02.

## Other queries

- Use `meituan_hotels` with area, check_in and check_out. Distinguish nightly prices from stay totals.
- Use `meituan_attractions` for ticket information, `meituan_itinerary` for day plans, and `meituan_vacations` for tours.
- Use `meituan_flights`, `meituan_trains` or `meituan_coaches` with origin, destination and a local YYYY-MM-DD departure. Use `meituan_local_transport` for city journeys or airport transfers.
- Use `meituan_travel` for other travel questions. These tools share a single natural-language endpoint. Do not automatically repeat a query across wrappers. Allow up to 120 seconds. Report incomplete responses and avoid promising availability.

Verify specific transit lines, transfers and journey times with maps_direction_transit_integrated or baidu_directions. Meituan can give inaccurate routes. Treat busy and unsupported replies as no result.

Use the tools for information only. Personal errands and coupon sessions are separate. Do not create orders, book tickets, claim coupons or share private itineraries. See the [official travel guide](https://developer.meituan.com/ai-hub/skill-list/detail/12).
