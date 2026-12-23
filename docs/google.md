# Optional Google Maps Platform tools

[Back to the example setup guide](setup.md)

The 21 recorded searches use other providers. Use this reference only if you plan to run Google tools, for example a route outside mainland China.

## Get a key

In [Google Cloud](https://console.cloud.google.com/apis/library), select a project and check pricing and billing requirements. Enable just the API in your row. Open [Credentials](https://console.cloud.google.com/apis/credentials), choose **Create credentials → API key**, edit the key, select **Restrict key** under API restrictions and select that API. Save it to the matching sensitive variable. Repeat for each API. Add server IP restrictions when you have stable outbound IPs. Set quotas before use.

For Maps Experience, look for `mapstools.googleapis.com`. Use the [Google Cloud API Library](https://console.cloud.google.com/apis/library) to confirm availability in your project.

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

For private prototyping only, the [Google Maps Demo Key](https://developers.google.com/maps/demo-key) currently allows 100 requests per supported API per day. If and only if the key in `GOOGLE_MAPS_API_KEY` is a verified demo key, set `GOOGLE_MAPS_DEMO_MODE=1` to use it for Maps Experience, Places (New), Geocoding v4, Routes Compute Routes, and Weather. The server relies on this manual switch. The separate Pro switch still applies. Remove demo mode before replacing a demo key with a standard key. Never enable billing just to test.

Demo mode blocks Compute Route Matrix, Roads, standalone Air Quality and standalone Pollen locally, even when paid keys are present. Places user photos and reviews are not available on demo and are not requested by this server. These are expected limits. Supported families do not guarantee that every option will work in every region. Keep preview secrets empty. On FastMCP Gateway disable both MCP request and response logging under Settings → General → Data Controls before any live queries.

## Handling results

- For `resolve_names` and `resolve_maps_urls`, send 1–20 exact places or single-place Maps links. Preserve order, confidence and failedRequests. Pass through Google's [saveToMapsUrl](https://developers.google.com/maps/ai/maps-experience-agent-tools/resolution-api) unchanged when present. It covers successful matches only. The user opens it and saves in Maps. No favorites or saved-list access.
- Stops are address strings, `{"placeId":"…"}` objects or numeric latitude/longitude objects. A route retrieval token expires after ten minutes. Use only public test venues for onboarding. Show route warnings and check individual matrix statuses.
- Follow [Maps Experience usage and attribution](https://developers.google.com/maps/ai/maps-experience-agent-tools#policies_and_terms_of_service) and [Places policies](https://developers.google.com/maps/documentation/places/web-service/policies). Show Google Maps source previews immediately after the supported content with direct placeUrl links. Keep third-party credits and route/weather attribution. Respect applicable service-specific retention limits. Place IDs have a storage exception under Places policies that does not extend to full results.
- The server disables Python logging. Google requests send supplied inputs to Google over TLS, using a fixed host and field mask, a header key and no redirects, automatic pagination or retries. Google requests have a 15-second timeout and 512 KiB response limit. Do not enable debug tracing.
- Host observability and chat history are separate. Before sending Maps content, verify that the host and client do not persist payloads and the model does not cache, store, train on or improve from that content. If these conditions cannot be met, leave the integration unkeyed. A private repo or OAuth by itself does not ensure these conditions.
