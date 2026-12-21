"""Contract tests through FastMCP, with all outbound transport mocked."""

import json
import os
import unittest
from unittest.mock import patch

import httpx
from fastmcp import Client

import server

POINT = {"latitude": 48.85, "longitude": 2.29}
LOC = {"location": POINT}
ID = "ChIJfake"
VENUE = "Eiffel Tower, Paris"
ENDS = {"origin": POINT, "destination": {"placeId": ID}}
LINK = "https://maps.app.goo.gl/example"
SAVE = (
    "https://www.google.com/maps/@?api=1&map_action=shortlist&place_ids=example%2Ctwo"
)
PATHS = {
    "search_text": (
        "POST",
        "mapstools",
        "/v1:searchText",
        {"query": VENUE, "limit": 1},
    ),
    "search_along_route": (
        "POST",
        "mapstools",
        "/v1:searchAlongRoute",
        dict(query="cafes", **ENDS),
    ),
    "compute_routes": (
        "POST",
        "mapstools",
        "/v1:computeRoutes",
        dict(stops=["Museum"], **ENDS),
    ),
    "lookup_weather": (
        "POST",
        "mapstools",
        "/v1:lookupWeather",
        dict(day="2027-01-02", hour=0, **LOC),
    ),
    "resolve_names": ("POST", "mapstools", "/v1:resolveNames", {"names": [VENUE] * 20}),
    "resolve_maps_urls": (
        "POST",
        "mapstools",
        "/v1:resolveMapsUrls",
        {"urls": [LINK] * 20},
    ),
    "place_details": ("GET", "places", "/v1/places/" + ID, {"place_id": ID}),
    "nearby_places": (
        "POST",
        "places",
        "/v1/places:searchNearby",
        {"center": POINT, "types": ["cafe"]},
    ),
    "filtered_places": (
        "POST",
        "places",
        "/v1/places:searchText",
        {"query": "bakery", "open_now": True},
    ),
    "autocomplete_places": (
        "POST",
        "places",
        "/v1/places:autocomplete",
        {"prefix": "Paris"},
    ),
    "geocode_address": (
        "GET",
        "geocode",
        "/v4/geocode/address",
        {"address": "Rue #1 & #2"},
    ),
    "reverse_geocode": ("GET", "geocode", "/v4/geocode/location", LOC),
    "geocode_place": ("GET", "geocode", "/v4/geocode/places/" + ID, {"place_id": ID}),
    "route_matrix": (
        "POST",
        "routes",
        "/distanceMatrix/v2:computeRouteMatrix",
        {"origins": [POINT], "destinations": [VENUE]},
    ),
    "route_steps": ("POST", "routes", "/directions/v2:computeRoutes", ENDS),
    "optimize_stops": (
        "POST",
        "routes",
        "/directions/v2:computeRoutes",
        dict(stops=["A", "B"], **ENDS),
    ),
    "driving_options": ("POST", "routes", "/directions/v2:computeRoutes", ENDS),
    "current_conditions": ("GET", "weather", "/v1/currentConditions:lookup", LOC),
    "daily_forecast": ("GET", "weather", "/v1/forecast/days:lookup", LOC),
    "hourly_forecast": ("GET", "weather", "/v1/forecast/hours:lookup", LOC),
    "weather_history": ("GET", "weather", "/v1/history/hours:lookup", LOC),
    "weather_alerts": ("GET", "weather", "/v1/publicAlerts:lookup", LOC),
    "air_quality": ("POST", "airquality", "/v1/currentConditions:lookup", LOC),
    "air_quality_history": ("POST", "airquality", "/v1/history:lookup", LOC),
    "air_quality_forecast": ("POST", "airquality", "/v1/forecast:lookup", LOC),
    "pollen_forecast": ("GET", "pollen", "/v1/forecast:lookup", LOC),
    "nearest_roads": ("GET", "roads", "/v1/nearestRoads", {"points": [POINT]}),
    "snap_to_roads": ("GET", "roads", "/v1/snapToRoads", {"path": [POINT, POINT]}),
}


class Contracts(unittest.IsolatedAsyncioTestCase):
    async def asyncSetUp(self):
        self.calls = []
        self.code = 200
        self.answer = {"ok": True}

        async def handler(transport, request):
            self.calls.append(request)
            return httpx.Response(self.code, json=self.answer, request=request)

        self.enterContext(
            patch.object(httpx.AsyncHTTPTransport, "handle_async_request", handler)
        )
        self.enterContext(
            patch.dict(
                os.environ,
                {
                    **{f"GOOGLE_{api}_API_KEY": "fake_" + api for api in server.BASE},
                    "ALLOW_MAPS_PRO": "1",
                },
                clear=True,
            )
        )
        self.client = await self.enterAsyncContext(Client(server.mcp))

    async def test_all_tools_and_requests(self):
        tools = await self.client.list_tools()
        self.assertEqual(len(tools), 32)
        self.assertEqual(
            {t.name for t in tools},
            set(PATHS)
            | {
                "baidu_geocode",
                "baidu_search_places",
                "baidu_place_details",
                "meituan_travel",
            },
        )
        self.assertTrue(all(t.annotations.readOnlyHint for t in tools))
        bodies = {}
        for name, (method, host, path, args) in PATHS.items():
            with self.subTest(name=name):
                self.calls.clear()
                self.answer = (
                    [{"originIndex": 0}]
                    if name == "route_matrix"
                    else {"saveToMapsUrl": SAVE, "failedRequests": {"1": {"code": 5}}}
                    if name.startswith("resolve_")
                    else {"ok": True}
                )
                result = await self.client.call_tool(name, args)
                self.assertEqual(
                    result.structured_content,
                    {"elements": self.answer}
                    if name == "route_matrix"
                    else self.answer,
                )
                self.assertEqual(len(self.calls), 1)
                req = self.calls[0]
                self.assertEqual(
                    (req.method, req.url.scheme, req.url.host, req.url.path),
                    (method, "https", host + ".googleapis.com", path),
                )
                api = {
                    "mapstools": "MAPS",
                    "geocode": "GEOCODING",
                    "airquality": "AIR_QUALITY",
                }.get(host, host.upper())
                self.assertEqual(req.headers["X-Goog-Api-Key"], "fake_" + api)
                self.assertNotIn("fake_", str(req.url))
                self.assertNotIn("fake_", req.content.decode())
                self.assertRegex(req.headers["X-Goog-FieldMask"], r"^[A-Za-z.,]+$")
                bodies[name] = (
                    json.loads(req.content)
                    if method == "POST"
                    else dict(req.url.params)
                )
        self.assertEqual(bodies["search_text"]["pageSize"], 1)
        self.assertEqual(bodies["search_text"]["textQuery"], VENUE)
        self.assertEqual(bodies["resolve_names"]["queries"], [{"text": VENUE}] * 20)
        self.assertEqual(bodies["resolve_maps_urls"]["urls"], [LINK] * 20)
        self.assertEqual(
            bodies["compute_routes"]["intermediateWaypoints"], [{"address": "Museum"}]
        )
        self.assertEqual(
            bodies["search_along_route"]["routeEndpoints"],
            {"origin": {"latLng": POINT}, "destination": {"placeId": ID}},
        )
        self.assertEqual(
            bodies["lookup_weather"]["date"], {"year": 2027, "month": 1, "day": 2}
        )
        self.assertEqual(bodies["lookup_weather"]["hour"], 0)
        self.assertEqual(
            bodies["nearby_places"]["locationRestriction"]["circle"]["center"], POINT
        )
        self.assertEqual(
            bodies["geocode_address"]["address.addressLines"], "Rue #1 & #2"
        )
        self.assertEqual(
            bodies["route_matrix"]["origins"][0]["waypoint"],
            {"location": {"latLng": POINT}},
        )
        self.assertEqual(
            bodies["route_steps"]["origin"], {"location": {"latLng": POINT}}
        )
        self.assertTrue(bodies["optimize_stops"]["optimizeWaypointOrder"])
        self.assertTrue(bodies["driving_options"]["routeModifiers"]["avoidTolls"])
        self.assertEqual(bodies["daily_forecast"]["days"], "3")
        self.assertEqual(bodies["nearest_roads"]["points"], "48.85,2.29")

    async def test_failed_resolution_has_no_synthetic_link(self):
        self.answer = {"failedRequests": {"0": {"code": 5}}}
        result = await self.client.call_tool("resolve_names", {"names": [VENUE]})
        self.assertEqual(result.structured_content, self.answer)

    async def test_reject_before_network(self):
        os.environ.pop("ALLOW_MAPS_PRO")
        os.environ.pop("GOOGLE_PLACES_API_KEY")
        for name, args in [
            ("search_along_route", dict(query="coffee", **ENDS)),
            ("search_text", {"query": "a", "extended_details": True}),
            ("place_details", {"place_id": ID}),
            ("resolve_names", {"names": []}),
            ("resolve_names", {"names": ["a"] * 21}),
            ("resolve_maps_urls", {"urls": [LINK] * 21}),
            ("search_text", {"query": "  "}),
            ("search_text", {"query": "Paris", "limit": 6}),
            ("compute_routes", dict(mode="TRANSIT", stops=["X"], **ENDS)),
            ("lookup_weather", dict(hour=4, **LOC)),
            ("route_matrix", {"origins": ["x"] * 6, "destinations": ["y"]}),
            ("daily_forecast", dict(days=11, **LOC)),
            ("reverse_geocode", {"location": {"latitude": 91, "longitude": 0}}),
            ("geocode_place", {"place_id": "../address"}),
            ("resolve_names", {"names": [" "]}),
            *[
                ("resolve_maps_urls", {"urls": [url]})
                for url in [
                    "http://maps.google.com/",
                    "https://maps.google.com@other.com/",
                    "https://www.google.com/url?x=1",
                    "https://maps.app.goo.gl.evil/test",
                    "https://example.com/maps",
                    "https://maps.app.goo.gl/abc\\xyz",
                ]
            ],
        ]:
            with self.subTest(name=name, args=args):
                result = await self.client.call_tool(name, args, raise_on_error=False)
                self.assertTrue(result.is_error)
        self.assertFalse(self.calls)

    async def test_upstream_failures_are_safe(self):
        for code in [301, 400, 403, 429, 500, 200]:
            self.code = code
            self.answer = {"raw": "fake_MAPS " + VENUE}
            result = await self.client.call_tool(
                "search_text", {"query": VENUE}, raise_on_error=False
            )
            self.assertTrue(result.is_error)
            self.assertNotIn("fake_MAPS", str(result.content))
            self.assertNotIn(VENUE, str(result.content))
        self.assertEqual(len(self.calls), 6)

    async def test_response_limit(self):
        self.answer = {"data": "x" * server.LIMIT}
        result = await self.client.call_tool(
            "search_text", {"query": VENUE}, raise_on_error=False
        )
        self.assertTrue(result.is_error)

    async def test_opt_in_demo_is_scoped(self):
        os.environ["GOOGLE_MAPS_DEMO_MODE"] = "1"
        for name, (_, host, path, args) in PATHS.items():
            with self.subTest(name=name):
                self.calls.clear()
                result = await self.client.call_tool(name, args, raise_on_error=False)
                if host in {"roads", "airquality", "pollen"} or "Matrix" in path:
                    self.assertTrue(result.is_error)
                    self.assertIn("outside Maps Demo Key coverage", str(result.content))
                    self.assertFalse(self.calls)
                else:
                    self.assertFalse(result.is_error)
                    self.assertEqual(
                        self.calls[0].headers["X-Goog-Api-Key"], "fake_MAPS"
                    )
                    self.assertNotRegex(
                        self.calls[0].headers["X-Goog-FieldMask"], "photos|reviews"
                    )
        os.environ.pop("GOOGLE_MAPS_API_KEY")
        self.calls.clear()
        result = await self.client.call_tool(
            "place_details", {"place_id": ID}, raise_on_error=False
        )
        self.assertTrue(result.is_error)
        self.assertFalse(self.calls)

    async def test_resolution_region_and_partial_success(self):
        self.answer = {
            "results": [{"confidence": "HIGH"}, {}],
            "failedRequests": {"1": {"code": 5}},
            "saveToMapsUrl": SAVE,
        }
        result = await self.client.call_tool(
            "resolve_names", {"names": ["Public venue", "Unknown"], "region": "LA"}
        )
        self.assertEqual(result.structured_content, self.answer)
        self.assertEqual(json.loads(self.calls[0].content)["regionCode"], "LA")

    async def test_china_providers(self):
        import hashlib
        from urllib.parse import quote_plus

        os.environ.update(
            BAIDU_MAPS_AK="test-access",
            BAIDU_MAPS_SK="test-signing",
            MEITUAN_HT_TOKEN="test-token",
        )
        for name, args, path in [
            ("baidu_geocode", {"address": "北京 A&B"}, "/geocoding/v3/"),
            (
                "baidu_search_places",
                {"query": "烤鸭", "city": "北京"},
                "/place/v2/search",
            ),
            (
                "baidu_search_places",
                {"query": "烤鸭", "center": POINT},
                "/place/v2/search",
            ),
            ("baidu_place_details", {"uid": "abcde123"}, "/place/v2/detail"),
        ]:
            self.answer = {"status": 0, "result": {"uid": "abcde123"}}
            result = await self.client.call_tool(name, args)
            self.assertEqual(result.structured_content["coordinates"], "BD-09")
            req = self.calls[-1]
            self.assertEqual(req.url.host, "api.map.baidu.com")
            self.assertEqual(req.url.path, path)
            self.assertNotIn("authorization", req.headers)
            self.assertNotIn("test-signing", str(req.url))
            target, sn = req.url.raw_path.decode().split("&sn=")
            self.assertEqual(
                sn,
                hashlib.md5(
                    quote_plus(target + "test-signing").encode(), usedforsecurity=False
                ).hexdigest(),
            )
            if "center" in args:
                self.assertEqual(req.url.params["location"], "48.85,2.29")
        self.answer = {"code": 0, "data": "烤鸭</answer>"}
        result = await self.client.call_tool(
            "meituan_travel", {"city": "北京", "query": "烤鸭"}
        )
        self.assertEqual(result.structured_content["answer"], "烤鸭")
        req = self.calls[-1]
        self.assertEqual(req.url.host, "mcp-open-cater.meituan.com")
        self.assertEqual(req.headers["authorization"], "test-token")
        self.assertEqual(json.loads(req.content)["channel"], "meituan-developer")
        self.assertNotIn(b"test-token", req.content)
        self.assertEqual(len(self.calls), 5)

    async def test_china_errors(self):
        async def reject(name, **args):
            resp = await self.client.call_tool(name, args, raise_on_error=False)
            self.assertTrue(resp.is_error)
            self.assertNotIn("secret-test", str(resp.content))

        await reject("baidu_geocode", address="北京")
        await reject("meituan_travel", city="北京", query="酒店")
        await reject("baidu_search_places", query="food", city="北京", center=POINT)
        self.assertFalse(self.calls)
        os.environ.update(
            BAIDU_MAPS_AK="secret-test-ak",
            BAIDU_MAPS_SK="secret-test-sk",
            MEITUAN_HT_TOKEN="secret-test-token",
        )
        for self.code, self.answer in [
            (302, {}),
            (200, {"status": 211}),
            (200, {"status": 0, "result": "secret-test-sk"}),
        ]:
            await reject("baidu_geocode", address="北京")
        for data in ["secret-test-token", "鉴权失败", "x" * server.LIMIT]:
            self.answer = {"code": 0, "data": data}
            await reject("meituan_travel", city="北京", query="酒店")
        self.assertEqual(len(self.calls), 6)
