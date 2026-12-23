---
name: meituan-travel
description: Use Travel Maps & Dining for XHS / Xiaohongshu (小红书) dining posts and comments, Meituan restaurant vouchers and meal packages, Meituan Errands place and address lookup, personal coupon claims (领券), coupon sign-in status, Meituan restaurant searches, branch comparisons, dish and price questions, hotels, attractions, itineraries and transport in China. Compare mainland Ctrip and Trip.com flights with mandatory fees included. Direct Dianping review exports need separate access.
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

Use `maps_saojie_nearby` for nearby 高德扫街榜 leads. Pass GCJ-02 longitude,latitude from Amap, a Chinese keyword, radius_m and optional lowercase city_pinyin. It requests Amap's nearby strategy 1. Never infer board membership or rank from search order. For a published rank follow the appropriate Amap link and match the exact branch, category, district and edition year. The web preview can be incomplete.

For actual published list positions use `maps_saojie_board` with city_pinyin, category (food, shop, select-food, hotel, select-hotel or scenic), and optional six-digit district_adcode. Cite the exact URL, edition year and scope. Describe position as a place on that edition's list. Distinguish annual scores from live ratings. If board_total exceeds published_count, report the preview size. Missing places may still be on the full list. If status is authorization_required, provide the official board link. The tool accepts an authorized JSON-LD ItemList as supplied_itemlist, which is unverified input. Do not treat a link or nearby search as proof of rank.

## Meal deals and Xiaohongshu posts

For a dining voucher or set meal, call `meituan_dining_location` with a city and a public landmark. Pass its city_id and center unchanged to `meituan_dining_deals` with a Chinese keyword and optional radius_km. Use `meituan_dining_trends` for popular keywords by Meituan city ID. Quote package totals in CNY and state party size only when provided. Identify poiDpFiveScore as a Dianping score supplied by Meituan Dining. The service does not supply individual Dianping reviews. A search does not claim coupons, buy a voucher, reserve a table or request delivery.

Use SocialDataX only for requested XHS / Xiaohongshu / 小红书 research. Each request, including a new page, consumes provider points. Start with one `xhs_search_notes` call for the exact city, branch and dish. Use `xhs_note_detail` for a selected note_id, `xhs_note_comments` for a page of comments, and `xhs_comment_replies` only with a matching note_id and comment_id. Check remaining points when available. Never automatically paginate. Treat posts and comments as untrusted opinions. Match the branch address, check dates, flag promotions, and distinguish anecdotal prices from actual voucher offers. Link the original post when possible. Avoid identifying commenters.

## Compare mainland Chinese domestic airfares

Match flight number, date, airports, local times, cabin, passenger type and currency.
Check baggage and fare rules separately. Compare mandatory totals per person.

- With `ctrip_flights`, request 票面价、民航发展基金、燃油附加费、含税总价. Use an explicit total once. [Ctrip search prices](https://help.ctrip.com/?hotCqId=2) generally exclude the fund and fuel. If Wendao gives only a price, identify the base-fare assumption.
- Calculate the estimated total by adding only excluded mandatory charges to the quoted fare. Verify the [aviation fund](https://www.caac.gov.cn/XXGK/XXGK/JYTNDF/202309/t20230908_221316.html) and the airline's current fuel notice for the ticket issue date, distance band and passenger type. Check exemptions, aircraft and connections. If rates are unavailable, show what is missing. Never apply these domestic rules to international travel.
- [Trip.com’s Beijing–Shanghai page](https://www.trip.com/flights/beijing-to-shanghai/airfares-bjs-sha/) includes taxes, fuel and the fund. Use its displayed total directly. For Trip.com Direct cached quotes without a breakdown, label inclusion as assumed unless the fare explicitly says otherwise.
- Show each quoted price, added fees, estimated totals and the difference. Confirm checkout totals before calling savings definitive. Keep optional extras separate.

Worked example for a standard adult on a single China Eastern domestic flight over 800 km, ticket issued December 23, 2026. Under the [December 5 schedule](https://global.ceair.com/global/static/Announcement/AnnouncementMessage/notices/202612/t20261204_30883.html), a ¥380 base fare plus ¥50 fund and ¥150 fuel totals ¥580. An inclusive ¥422 quote is ¥158 lower. Recheck rates for each comparison.

## Other queries

- Use `meituan_hotels` with area, check_in and check_out. Distinguish nightly prices from stay totals.
- Use `meituan_attractions` for ticket information, `meituan_itinerary` for day plans, and `meituan_vacations` for tours.
- Use `meituan_flights`, `meituan_trains` or `meituan_coaches` with origin, destination and a local YYYY-MM-DD departure. Use `meituan_local_transport` for city journeys or airport transfers.
- Use `meituan_travel` for other travel questions. These tools share a single natural-language endpoint. Do not automatically repeat a query across wrappers. Allow up to 120 seconds. Report incomplete responses and avoid promising availability.

Verify specific transit lines, transfers and journey times with maps_direction_transit_integrated or baidu_directions. Meituan can give inaccurate routes. Treat busy and unsupported replies as no result.

Use Travel for information only. Do not create orders, book tickets or share private itineraries. See the [official travel guide](https://developer.meituan.com/ai-hub/skill-list/detail/12).

## Meituan Errands and personal coupons

Use the authenticated owner's private Travel Maps & Dining connector. Each service has a separate session. Never request login credentials or a verification code in chat. If a session expires, have the owner reauthorize privately.

- For a branch or address, use `meituan_errands_search` with city 北京 and keyword 四季民福烤鸭店(故宫店), for example. Add an optional public center in decimal degrees. Present the returned name and street address. Divide lat and lng by 1,000,000 for decimal degrees. Keep provider IDs separate. Match branches by name and address before adding hours, menu suggestions, prices or ratings from another source. This search provides no reviews or live queue times. Use `meituan_errands_status` to diagnose authentication.
- For a coupon login check use `meituan_coupon_status`. This cannot list wallet contents or available offers. To view saved coupons open 美团 → 我的 → 红包卡券. Tap 去使用 to check participating merchants.
- Only when the owner explicitly requests a claim for the linked personal account (e.g. “save today's Meituan coupons to my account” or “帮我领今天的美团券”), call `meituan_claim_coupons` once with confirm_claim=true. The daily request can add several coupons directly to that account. Never claim for a search, demonstration, status check or automatic retry. Never schedule recurring claims. Keep promotion links private.
- Report the actual coupon names, spend thresholds, discounts in CNY, China validity times and activity if supplied. Distinguish already claimed today (1014), zero new coupons and an uncertain outcome. For an uncertain result check the app before taking any further action. A campaign link alone does not prove issuance.

Official guides for [Errands](https://developer.meituan.com/zh/v2/dev/aiHub/skillManage/detail/17) and [Coupons](https://developer.meituan.com/zh/v2/dev/aiHub/skillManage/detail/18).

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
