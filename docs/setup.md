# Run the playground searches on your own server

**Just exploring?** [Open the recorded playground](https://noahsilv.github.io/travel-mcp/). It runs locally in your browser. No login, API keys or installation required.

**Want live results?** Pick an example below. Follow the provider links in its row, then [save the credentials in Horizon](#horizon). Start with **12306** for rail only, **Amap** for places and weather, or **Amap + Meituan Travel** for the Gulou bar crawl. You can skip Google Cloud for all 21 examples.

## Get a credential

| Provider | Where to start | Sensitive variable in Horizon |
| --- | --- | --- |
| [Amap](#amap) | [My Apps](https://console.amap.com/dev/key/app) | `AMAP_WEB_SERVICE_KEY` |
| [Meituan Travel](#meituan-travel) | [Developer token](https://developer.meituan.com/zh/v2/dev/token) | `MEITUAN_HT_TOKEN` |
| [Baidu Maps](#baidu-maps) | [Application Management](https://lbsyun.baidu.com/apiconsole/key) | `BAIDU_MAPS_AK` and `BAIDU_MAPS_SK` |
| [Meituan Union](#meituan-union) | [Dining assistant login](https://github.com/Meituan-Union/meituan-coupon-order-assistant) | `MEITUAN_DINING_TOKEN` |
| [SocialDataX](#socialdatax) | [Account and API keys](https://socialdatax.com/developers) | `SOCIALDATAX_API_KEY` |
| [Ctrip Wendao](#ctrip-wendao) | [Personal token](https://www.ctrip.com/wendao/openclaw) | `CTRIP_WENDAO_API_TOKEN` |
| [12306](#12306) | Public train data | None |

## Which credentials do I need?

Each row covers the complete example. Set up only the parts you want to run. For instance, the Shanghai dumpling deals alone need Meituan Union. Reading the comments adds SocialDataX. Walking directions add Amap.

| Recorded example | Providers for a live search |
| --- | --- |
| [Shanghai dumplings](https://noahsilv.github.io/travel-mcp/#buns) | [Meituan Union](#meituan-union) + [SocialDataX](#socialdatax) + [Amap](#amap) |
| [Bai food in Dali](https://noahsilv.github.io/travel-mcp/#dali) | [Meituan Travel](#meituan-travel) + [Baidu Maps](#baidu-maps) |
| [Halal in Xi’an](https://noahsilv.github.io/travel-mcp/#halal) | [Amap](#amap) + [Baidu Maps](#baidu-maps) |
| [Vegetarian Chengdu](https://noahsilv.github.io/travel-mcp/#veg) | [Meituan Travel](#meituan-travel) + [Amap](#amap) |
| [Read past the hype](https://noahsilv.github.io/travel-mcp/#reviews) | [SocialDataX](#socialdatax) + [Amap](#amap) + [Meituan Travel](#meituan-travel) |
| [Gulou bar crawl](https://noahsilv.github.io/travel-mcp/#gulou) | [Meituan Travel](#meituan-travel) + [Amap](#amap) |
| [Cycling Lake Erhai](https://noahsilv.github.io/travel-mcp/#erhai) | [Meituan Travel](#meituan-travel) + [Amap](#amap) |
| [Yangshuo with kids](https://noahsilv.github.io/travel-mcp/#family) | [Ctrip Wendao](#ctrip-wendao) + [Amap](#amap) |
| [Free Bund sights](https://noahsilv.github.io/travel-mcp/#bund) | [Ctrip Wendao](#ctrip-wendao) + [Amap](#amap) |
| [Surf in Sanya](https://noahsilv.github.io/travel-mcp/#surf) | [Amap](#amap) + [Meituan Travel](#meituan-travel) |
| [Beat the 3 pm cutoff](https://noahsilv.github.io/travel-mcp/#train) | [12306](#12306) + [Amap](#amap) |
| [Worth the upgrade?](https://noahsilv.github.io/travel-mcp/#upgrade) | [12306](#12306) |
| [A two-minute transfer?](https://noahsilv.github.io/travel-mcp/#split) | [12306](#12306) |
| [Which airport?](https://noahsilv.github.io/travel-mcp/#flight) | [Ctrip Wendao](#ctrip-wendao) |
| [Art Deco hotel + dinner](https://noahsilv.github.io/travel-mcp/#stay) | [Ctrip Wendao](#ctrip-wendao) + [Meituan Travel](#meituan-travel) + [Amap](#amap) |
| [Two nights on the Bund](https://noahsilv.github.io/travel-mcp/#hotel) | [Ctrip Wendao](#ctrip-wendao) + [Amap](#amap) |
| [Store a suitcase](https://noahsilv.github.io/travel-mcp/#bags) | [Amap](#amap) + [Baidu Maps](#baidu-maps) |
| [Accessible restrooms](https://noahsilv.github.io/travel-mcp/#access) | [Amap](#amap) |
| [Charge an EV](https://noahsilv.github.io/travel-mcp/#ev) | [Amap](#amap) |
| [A nursing break](https://noahsilv.github.io/travel-mcp/#baby) | [Amap](#amap) |
| [Pack for two climates](https://noahsilv.github.io/travel-mcp/#weather) | [Amap](#amap) |

## 12306

**No API key or railway login.** Your private Horizon server still requires OAuth sign-in. The rail tools use public China Railway data. Allow outbound HTTPS to `www.12306.cn`, `kyfw.12306.cn` and `search.12306.cn`.

**Test** — Get the date with `rail12306_date`, then run `rail12306_tickets` with tomorrow’s date in China, `origin="VNP"`, `destination="AOH"` and `limit=2`. Look for train numbers, times and seats. Use a current travel date instead of the recorded example’s date.

## Amap

**Save** `AMAP_WEB_SERVICE_KEY` · places, walking, cycling, transit and weather

1. Sign in to [Amap Developer](https://console.amap.com/dev/key/app). Register as a developer and complete any identity checks shown.
2. Go to **应用管理 → 我的应用 → 创建新应用**. Give the application a name, for example Travel MCP.
3. Under that application, click **添加 Key**. Choose **Web 服务** under **服务平台**. The similarly named **Web 端 (JS API)** is for browser apps.
4. Copy the Web Service **Key** into the sensitive variable above. See [Amap’s Web Service setup](https://lbs.amap.com/api/webservice/create-project-and-key) and [Amap’s MCP key guide](https://lbs.amap.com/api/mcp-server/create-project-and-key).

**Test** — Run `maps_weather` with `city="北京"`. For Gulou, search `maps_text_search` for `keywords="元古酒馆 南锣鼓巷"` with `city="北京"`, then pass the matching ID to `maps_search_detail`.

The optional restaurant ranking reader has [separate access requirements](../README.md#board-reader-access). A Web Service key alone does not authorize direct ranking-page retrieval. The review example can still use the Meituan branch and Amap place results.

## Meituan Travel

**Save** `MEITUAN_HT_TOKEN` · restaurant recommendations, branch research and attractions

1. Sign in to the [Meituan developer token page](https://developer.meituan.com/zh/v2/dev/token). If prompted, complete individual developer registration (**个人开发者**).
2. Follow the token creation flow for your developer account. Check that the account can use [Meituan Travel](https://developer.meituan.com/ai-hub/skill-list/detail/12).
3. Copy the issued API token into the variable above, without quotes or a Bearer prefix. See the [Travel client documentation](https://www.npmjs.com/package/@meituan-travel/ht-ai).

**Test** — Run `meituan_restaurants` with `city="北京市"`, `area="鼓楼"`, `query="胡同里的鸡尾酒吧，列出店名和地址"` and `limit=3`. Allow up to two minutes. Match the returned addresses in Amap before routing.

## Baidu Maps

**Save** `BAIDU_MAPS_AK` and `BAIDU_MAPS_SK` · place search and walking directions

1. Sign in to [Baidu Maps Application Management](https://lbsyun.baidu.com/apiconsole/key). Complete developer verification if prompted.
2. Choose **创建应用** and set **应用类型** to **服务端**. Enable place search (**地点检索**) and Direction Lite (**轻量级路线规划**) for the Dali example.
3. Choose **SN 校验** for request verification. Save the application and open its details.
4. Copy the access key **AK** and its matching signing secret **SK** into their two separate variables. The server calculates the signature for each request. See [Baidu’s AK and SK guide](https://lbsyun.baidu.com/faq/details?id=2298&title=2639).

**Test** — Run `baidu_search_places` with `city="大理市"` and `query="感通一家人 洪武路"`. Repeat for `大理古城南门`. For `baidu_directions`, use the two Baidu results as latitude and longitude in walking mode. Use Baidu’s BD-09 coordinates throughout.

The [local Baidu link example](../README.md#demo) uses `baidu_uri` and needs neither key. It builds a URL without fetching directions.

## Meituan Union

**Required for deals** — `MEITUAN_DINING_TOKEN` from an eligible Meituan Union session. The steps below describe local sign-in. Availability of a transferable token for Horizon is unverified.

1. Open the [official Meituan Union assistant](https://github.com/Meituan-Union/meituan-coupon-order-assistant). Follow its local setup instructions and complete the login step (**导购下单 Step 2**). Stop before coupon or order actions.
2. The assistant requests an authorization link with `auth-get-code`. Scan its QR code in the Meituan app or open the authorization link on your phone. Approve the dining session. The assistant checks completion with `auth-poll-token`.
3. If the provider permits hosted use and provides access to the resulting user token, transfer that value privately into the sensitive variable. The assistant calls it `USER_TOKEN`. A device token, QR URL or Travel developer token will not work. If your client only manages a local login, leave hosted deals disabled. Travel MCP cannot import that session automatically.

**Test** — Call `meituan_dining_location` with `landmark="上海南京东路地铁站"`. Pass its `center` and `city_id` to `meituan_dining_deals` with `keyword="生煎"` and `radius_km=2`. Only the deal search tests the token. A successful landmark lookup alone does not.

## SocialDataX

**Save** `SOCIALDATAX_API_KEY` · RedNote / Xiaohongshu posts and comments

1. Sign in to [SocialDataX](https://socialdatax.com/developers). Open your account’s **API Key** management area. Create or select a key that has access to Xiaohongshu.
2. Copy the API key into the variable above. Travel MCP supplies the authorization header. A QR login for a different client does not populate this variable.
3. Check the [provider’s pricing and access rules](https://socialdatax.com/api-docs/). Search and comment pages consume points separately.

**Test** — Run `social_balance` first. This checks the key without spending search points. To reproduce the RedNote example, budget for a page of `xhs_search_notes` followed by one `xhs_note_comments` call using a returned `note_id`.

## Ctrip Wendao

**Save** `CTRIP_WENDAO_API_TOKEN` · mainland flights, hotels, sights and activities

1. Open [携程问道](https://www.ctrip.com/wendao/openclaw) and sign in to your own mainland Ctrip account.
2. Use the personal API token section to apply for or generate a token. Copy its value into the sensitive variable and note the expiry date. Renew through the same page.
3. Use the [Wendao skill documentation](https://github.com/trips-ai/tripai-skill/blob/main/SKILL.md) for provider details. Trip.com Direct is a separate integration.

**Test** — Run `ctrip_attractions` with `query="上海外滩附近步行可达的三个免费景点"`. Expect generated recommendations. For flights and hotels use future dates.

## Horizon

[FastMCP Gateway](https://gofastmcp.com/docs/deployment/fastmcp-gateway), formerly Horizon, hosts the private MCP endpoint. GitHub Pages serves only the public replay.

1. Fork [travel-mcp](https://github.com/noahsilv/travel-mcp). Sign in to [Horizon](https://horizon.prefect.io/), choose a personal workspace and connect your GitHub fork.
2. Create a server from the repository root on `main`. Use Python **3.12** and entry point **`server.py:mcp`**. Keep the dependency files at the root.
3. Require authentication and restrict access to the owner. Under **Settings → General → Data Controls**, disable MCP request and response logging before live queries.
4. Open the server’s **Environment Variables** settings. Add one variable per value using the exact names above. Mark each **Sensitive** and scope it to **Production**. Leave preview secrets empty. Never paste credentials into chat, tool arguments, GitHub or logs.
5. Deploy or redeploy after changing variables. On **Deployments**, match the **Live** commit to your branch. Copy the MCP URL from the connection panel into your client and sign in with OAuth.
6. Check that anonymous access is denied. Run the test in your chosen provider section. A tool can appear in the list even when the provider rejects calls or the credential is missing.

For local use, supply the same environment variables privately to the server process and run `python server.py` over stdio. See [local verification](../README.md#local-verification).

## Other integrations

The examples do not need [Google Maps Platform](google.md), Meituan Errands or coupons.

| Official starting point | What to authorize and save |
| --- | --- |
| [Errands skill](https://developer.meituan.com/zh/v2/dev/aiHub/skillManage/detail/17) | Complete the official CLI login. Map its MCP access token to `MEITUAN_ERRANDS_TOKEN`. Test with `meituan_errands_status`. |
| [Coupon skill](https://developer.meituan.com/zh/v2/dev/aiHub/skillManage/detail/18) | Complete the coupon skill’s login. Store its token in `MEITUAN_COUPON_TOKEN` and the provider’s matching `aiScene` in `MEITUAN_COUPON_SCENE`. Use `meituan_coupon_status` to verify the session. Do not claim a coupon as a test. |

## If a tool fails

- **No tools** — Check the build log for dependency or entry point errors, confirm the Live revision, then reconnect with OAuth.
- **Missing credential** — Check spelling, Production scope and whether a new deployment actually went live. A listed tool may still need authorization.
- **Provider rejection** — Check service permissions, quota, expiry and account eligibility in the provider console. Renew privately and redeploy. Avoid automatic retries of paid calls.
- **Changing a key** — Replace the sensitive variable, redeploy and verify a small request. Revoke the old key at the provider. If exposed, revoke it immediately.
