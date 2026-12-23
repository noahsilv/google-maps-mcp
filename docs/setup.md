# Get provider keys and host Travel MCP on Horizon

[Back to the demo](../README.md#demo) · [Official FastMCP Gateway guide](https://gofastmcp.com/docs/deployment/fastmcp-gateway)

Horizon is now called FastMCP Gateway. This project runs from GitHub with a private, authenticated endpoint. Forking the public code gives you no access to the hosted instance or its provider accounts.

## Choose a starting point

| Goal | What you need |
| --- | --- |
| Try the [local example](../README.md#demo) or list tools | No keys. The Baidu route URL is built locally. |
| Reproduce the food search | Meituan Union dining authorization |
| Read RedNote comments | SocialDataX key and points |
| Check train fares like the demo | Built-in [12306 tools](../README.md#china-railway-12306) need no key. Allow outbound HTTPS to www.12306.cn, kyfw.12306.cn and search.12306.cn. For mainland Ctrip searches use Wendao below. |
| Use one mapping provider | Only that provider’s credentials |

## How this server is hosted

1. Fork [travel-mcp](https://github.com/noahsilv/travel-mcp). Sign in to [Horizon](https://horizon.prefect.io/) and choose a personal workspace. Connect GitHub and grant the installation access to your fork.
2. Create a server from GitHub. Select your fork, branch `main`, repository root, Python **3.12** and entry point **`server.py:mcp`**. Keep the root dependency files in place. The platform imports the FastMCP object.
3. Require authentication and restrict access to the owner before exposing the server. Gateway handles OAuth. Keep preview deployments free of production credentials. If owner-only access is unavailable, use local stdio instead.
4. Deploy without keys first. Under Deployments, match the **Live** commit to the commit on your branch. Pushes to the connected branch trigger new builds, including documentation updates. After a repository rename, open the source link and compare commit IDs even if an old label remains.
5. Copy the MCP URL from the server’s connection panel into your client’s remote MCP settings. Complete OAuth as the owner. Check that an anonymous client cannot list tools and the authenticated client discovers **111 tools**. Try `baidu_uri` with the [README example](../README.md#demo).
6. In the server’s environment variables, add only the names you need below. Mark each credential **Sensitive** and scope it to **Production**. Redeploy the latest commit after changing secrets. Refresh the client’s tools and run one small public search. Never paste credentials into chat, tool inputs, source files, screenshots or logs.

## Google Maps Platform

In [Google Cloud](https://console.cloud.google.com/apis/library), select a project and check pricing and billing requirements. Enable just the API in your row. Open [Credentials](https://console.cloud.google.com/apis/credentials), choose **Create credentials → API key**, edit the key, select **Restrict key** under API restrictions and select that API. Save it to the matching sensitive variable. Repeat for each API. Add server IP restrictions when you have stable outbound IPs. Set quotas before use.

| API to enable | Gateway variable |
| --- | --- |
| Maps Grounding / Maps Experience (`mapstools.googleapis.com`) | `GOOGLE_MAPS_API_KEY` |
| Places API (New) | `GOOGLE_PLACES_API_KEY` |
| Geocoding API (v4 requests) | `GOOGLE_GEOCODING_API_KEY` |
| Routes API | `GOOGLE_ROUTES_API_KEY` |
| Weather API | `GOOGLE_WEATHER_API_KEY` |
| Air Quality API | `GOOGLE_AIR_QUALITY_API_KEY` |
| Pollen API | `GOOGLE_POLLEN_API_KEY` |
| Roads API | `GOOGLE_ROADS_API_KEY` |

See [API references and cost tiers](../README.md#deployment). Leave `ALLOW_MAPS_PRO` off unless you intend to pay for Pro queries. For experiments see [demo key limits](../README.md#demo-key-testing). Never turn on demo mode for a standard key.

## China maps, travel and social research

- **Amap / Gaode** — Sign in to [My Apps](https://console.amap.com/dev/key/app), complete developer verification if requested, create an application and add a **Web 服务** key. Put that key in `AMAP_WEB_SERVICE_KEY`. Leave direct board web access disabled unless separately authorized.
- **Baidu Maps** — Open [Application Management](https://lbsyun.baidu.com/apiconsole/key), create a server application (服务端), select the Web APIs you need and choose **SN** verification. Save the access key as `BAIDU_MAPS_AK` and its matching signing secret as `BAIDU_MAPS_SK`. The server computes the signature.
- **Mainland Ctrip** — Sign in on [携程问道](https://www.ctrip.com/wendao/openclaw), apply for or generate a personal API token and store it as `CTRIP_WENDAO_API_TOKEN`. Note the expiry date and renew through the same page. Start with a route and date. Very narrow queries can return a provider error.
- **RedNote and other social platforms** — Sign in to [SocialDataX](https://socialdatax.com/), open the API key area in your account, create a key and set `SOCIALDATAX_API_KEY`. Check [API access and pricing](https://socialdatax.com/api-docs/). Use `social_balance` first. Search and comment pages consume points separately.

## Meituan authorizations

Meituan uses different sessions for different products. Use the provider’s official sign-in or QR authorization for your account. Some skills manage sessions locally. If the provider does not offer an authorized credential for hosted use, leave that integration disabled. Never extract browser cookies or use someone else’s session.

| Official starting point | What to authorize and save |
| --- | --- |
| [Travel skill](https://developer.meituan.com/ai-hub/skill-list/detail/12) | Follow the skill’s account authorization for travel queries. Save the issued travel token as `MEITUAN_HT_TOKEN`. |
| [Union dining assistant](https://github.com/Meituan-Union/meituan-coupon-order-assistant) | Complete the assistant’s login step (authorization link and confirmation). Save the authorized user token as `MEITUAN_DINING_TOKEN`. The device identifier is a different value. No order is needed. |
| [Errands skill](https://developer.meituan.com/zh/v2/dev/aiHub/skillManage/detail/17) | Complete the official CLI login. Map its MCP access token to `MEITUAN_ERRANDS_TOKEN`. Test with `meituan_errands_status`. |
| [Coupon skill](https://developer.meituan.com/zh/v2/dev/aiHub/skillManage/detail/18) | Complete the coupon skill’s login. Store its token in `MEITUAN_COUPON_TOKEN` and the provider’s matching `aiScene` in `MEITUAN_COUPON_SCENE`. Use `meituan_coupon_status` to verify the session. Do not claim a coupon as a test. |

## If a tool fails

- **No tools** — Check the build log for dependency or entry point errors, confirm the Live revision, then reconnect with OAuth.
- **Missing credential** — Check spelling, Production scope and whether a new deployment actually went live. Tool discovery works without keys.
- **Provider rejection** — Check service permissions, quota, expiry and account eligibility in the provider console. Renew privately and redeploy. Avoid automatic retries of paid calls.
- **Changing a key** — Replace the sensitive variable, redeploy and verify a small request. Revoke the old key at the provider. If exposed, revoke it immediately.
