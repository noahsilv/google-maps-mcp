"""Contract tests through FastMCP, with all outbound transport mocked."""

import json
import os
import unittest
from datetime import date, timedelta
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


START = "116.397428,39.90923"
END = "116.407526,39.90403"
PAIR = {"origin": START, "destination": END}
AMAP = {
    "maps_geo": {"address": "北京市天安门"},
    "maps_regeocode": {"location": START},
    "maps_weather": {"city": "北京"},
    "maps_ip_location": {"ip": "114.114.114.114"},
    "maps_text_search": {"keywords": "故宫博物院", "city": "北京", "citylimit": True},
    "maps_search_detail": {"id": "B000A8UIN8"},
    "maps_around_search": {
        "keywords": "烤鸭",
        "location": START,
        "radius": "2000",
        "strategy": 1,
    },
    "maps_direction_driving": PAIR,
    "maps_direction_bicycling": PAIR,
    "maps_direction_walking": PAIR,
    "maps_direction_transit_integrated": {**PAIR, "city": "北京", "cityd": "北京"},
    "maps_distance": {"origins": START, "destination": END, "type": "0"},
    "maps_schema_navi": {"lon": "116.397428", "lat": "39.90923"},
    "maps_schema_take_taxi": {
        "dlon": "116.397428",
        "dlat": "39.90923",
        "dname": "天安门",
    },
    "maps_schema_personal_map": {
        "orgName": "北京",
        "lineList": [
            {
                "title": "故宫",
                "pointInfoList": [
                    {
                        "lat": 39.916,
                        "lon": 116.397,
                        "name": "故宫博物院",
                        "poiId": "B000A8UIN8",
                    }
                ],
            }
        ],
    },
}


P = {"latitude": 39.915, "longitude": 116.417}
Q = {"latitude": 39.920867, "longitude": 116.409241}
BAIDU = {
    "baidu_geocode": {"address": "北京市海淀区上地十街10号"},
    "baidu_reverse_geocode": {"location": P},
    "baidu_search_places": {"query": "烤鸭", "center": P},
    "baidu_place_details": {"uid": "138d1329c51e33bf8bf15ddb"},
    "baidu_directions_matrix": {"origins": [P], "destinations": [Q]},
    "baidu_directions": {"origin": P, "destination": Q},
    "baidu_weather": {"district_id": "110101"},
    "baidu_ip_location": {"ip": "202.198.16.3"},
    "baidu_road_traffic": {"model": "road", "road_name": "东二环", "city": "北京市"},
    "baidu_search_pro": {"query": "适合家庭聚餐的烤鸭店", "region": "北京市"},
    "baidu_district_search": {"keyword": "东城区"},
    "baidu_uri": {"service": "search", "region": "北京", "query": "故宫"},
    "baidu_geoconv": {"coords": "116.397,39.91"},
    "baidu_mark": {
        "text_content": "北京一日游，从天安门广场步行到故宫博物院，再到景山公园。",
        "confirm_share": True,
    },
}

D1 = (date.today() + timedelta(days=7)).isoformat()
D2 = (date.today() + timedelta(days=8)).isoformat()
MEITUAN = {
    "meituan_travel": {"city": "北京", "query": "推荐一个故宫附近的景点，只说名称。"},
    "meituan_restaurants": {
        "city": "北京",
        "area": "王府井",
        "query": "烤鸭",
        "limit": 1,
    },
    "meituan_restaurant_details": {"city": "北京", "branch": "四季民福烤鸭店故宫店"},
    "meituan_compare_restaurants": {
        "city": "北京",
        "branches": ["四季民福烤鸭店故宫店", "大鸭梨烤鸭王府井臻选店"],
    },
    "meituan_hotels": {
        "city": "北京",
        "area": "王府井",
        "check_in": D1,
        "check_out": D2,
        "preferences": "一家酒店即可",
    },
    "meituan_attractions": {"city": "北京", "query": "天坛开放时间"},
    "meituan_itinerary": {"city": "北京", "days": 1, "interests": "故宫附近，简短"},
    "meituan_local_transport": {
        "city": "北京",
        "origin": "北京站",
        "destination": "王府井",
    },
    "meituan_vacations": {
        "city": "北京",
        "destination": "天津",
        "preferences": "一日游",
    },
}
MEITUAN["meituan_trains"] = {"origin": "北京", "destination": "上海", "departure": D1}
MEITUAN["meituan_flights"] = {"origin": "北京", "destination": "上海", "departure": D1}
MEITUAN["meituan_coaches"] = {"origin": "北京", "destination": "上海", "departure": D1}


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
        self.assertEqual(len(tools), 111)
        self.assertEqual(
            {t.name for t in tools},
            set(PATHS)
            | {"ctrip_hotels","ctrip_flights","ctrip_trains","ctrip_attractions","ctrip_activities","ctrip_events","ctrip_wendao","rail12306_date","rail12306_station","rail12306_city_stations","rail12306_tickets","rail12306_transfers","rail12306_stops"}
            | {
                "social_detail",
                "social_transcript_status",
                "restaurant_research",
                "social_creator_profile",
                "social_creator_posts",
                "social_resolve_xhs",
                "social_balance",
                "social_search",
                "social_transcript_submit",
                "social_creator_search",
                "social_trending",
                "social_comments",
                "social_replies",
            }
            | set(AMAP)
            | {
                "bus_line_lookup",
                "future_drive_eta",
                "maps_saojie_nearby",
                "maps_saojie_board",
            }
            | set(BAIDU)
            | set(MEITUAN)
            | {
                "meituan_errands_search",
                "xhs_search_notes",
                "xhs_note_detail",
                "xhs_note_comments",
                "xhs_comment_replies",
                "meituan_dining_deals",
                "meituan_dining_deal_detail",
                "meituan_dining_location",
                "meituan_dining_trends",
                "meituan_errands_status",
                "meituan_coupon_status",
                "meituan_claim_coupons",
            },
        )
        self.assertEqual(
            [t.name for t in tools if not t.annotations.readOnlyHint],
            ["baidu_mark", "meituan_claim_coupons", "social_transcript_submit"],
        )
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

    async def test_amap_tools(self):
        os.environ["AMAP_WEB_SERVICE_KEY"] = "test-amap"
        with patch.object(server, "Client") as client:
            remote = client.return_value.__aenter__.return_value
            remote.call_tool.return_value.content = []
            remote.call_tool.return_value.structured_content = {"ok": True}
            for name, args in AMAP.items():
                result = await self.client.call_tool(name, args)
                self.assertEqual(result.structured_content["source"], "Amap")
                remote.call_tool.assert_awaited_with(name, args)
            remote.call_tool.return_value.structured_content = {"message": "test-amap"}
            res = await self.client.call_tool(
                "maps_geo", AMAP["maps_geo"], raise_on_error=False
            )
            self.assertTrue(res.is_error)
            self.assertNotIn("test-amap", str(res.content))
        self.answer = {
            "status": "1",
            "buslines": [{"name": "1路", "busstops": [{"name": "中山公园"}]}],
        }
        bus = await self.client.call_tool(
            "bus_line_lookup", {"line": "1路", "city": "北京"}
        )
        self.assertEqual(
            bus.structured_content["lines"][0]["stops"][0]["name"], "中山公园"
        )
        self.answer = {
            "errcode": 0,
            "data": {"time_infos": [{"starttime": 10, "elements": [{"duration": 35}]}]},
        }
        when = (server.datetime.now(server.UTC) + server.timedelta(hours=2)).isoformat()
        eta = await self.client.call_tool(
            "future_drive_eta", {**PAIR, "departure": when}
        )
        self.assertEqual(
            eta.structured_content["forecast"][0]["routes"][0]["duration_minutes"], 35
        )
        self.assertEqual(len(self.calls), 2)
        for req in self.calls:
            self.assertEqual(req.url.host, "restapi.amap.com")
            self.assertEqual(req.url.params["key"], "test-amap")
        invalid = await self.client.call_tool(
            "future_drive_eta",
            {**PAIR, "departure": "2020-01-01T00:00:00"},
            raise_on_error=False,
        )
        self.assertTrue(invalid.is_error)
        self.assertEqual(len(self.calls), 2)

    async def test_amap_redaction(self):
        os.environ["AMAP_WEB_SERVICE_KEY"] = "synthetic-amap-secret"
        self.answer = {
            "errcode": "10012",
            "errmsg": "INSUFFICIENT_PRIVILEGES",
            "key": "synthetic-amap-secret",
        }
        when = (server.datetime.now(server.UTC) + server.timedelta(hours=2)).isoformat()
        result = await self.client.call_tool(
            "future_drive_eta", {**PAIR, "departure": when}, raise_on_error=False
        )
        self.assertTrue(result.is_error)
        self.assertIn("10012", str(result.content))
        self.assertNotIn("synthetic-amap-secret", str(result.content))
        with patch.object(server, "Client") as client:
            from types import SimpleNamespace

            res = client.return_value.__aenter__.return_value.call_tool.return_value
            res.structured_content = None
            for name, text, expected in [
                (
                    "maps_schema_take_taxi",
                    "打开amapuri://drive/takeTaxi?test=1",
                    {"uri": "amapuri://drive/takeTaxi?test=1"},
                ),
                (
                    "maps_geo",
                    '{"results":[{"city":"北京"}]}',
                    {"results": [{"city": "北京"}]},
                ),
                ("maps_ip_location", '{"province":"","city":""}', None),
            ]:
                res.content = [SimpleNamespace(type="text", text=text)]
                result = await self.client.call_tool(name, AMAP[name])
                self.assertEqual(result.structured_content["data"], expected)

    async def test_travel_catalog(self):
        os.environ.update(
            BAIDU_MAPS_AK="exampleAK",
            BAIDU_MAPS_SK="exampleSK",
            MEITUAN_HT_TOKEN="exampleMT",
        )
        self.answer = {
            "status": 0,
            "result": {"routes": [{"duration": 50, "distance": 112}]},
        }
        for name, args in BAIDU.items():
            if name == "baidu_mark":
                continue
            result = await self.client.call_tool(name, args)
            if name == "baidu_directions_matrix":
                self.assertEqual(
                    result.structured_content["pairs"][0]["route"]["distance"], 112
                )
                self.assertIn("timestamp", self.calls[-1].url.params)
        self.calls.clear()
        denied = await self.client.call_tool(
            "baidu_mark", {"text_content": "example"}, raise_on_error=False
        )
        self.assertTrue(denied.is_error)
        self.assertFalse(self.calls)
        self.answer = {"status": 240}
        denied = await self.client.call_tool(
            "baidu_mark", BAIDU["baidu_mark"], raise_on_error=False
        )
        self.assertIn("240", str(denied.content))
        self.assertNotIn("exampleSK", str(self.calls[-1].content))
        self.assertNotIn("authorization", self.calls[-1].headers)
        self.answer = {"code": 0, "data": "test result"}
        self.calls.clear()
        for name, args in MEITUAN.items():
            r = await self.client.call_tool(name, args)
            self.assertEqual(r.structured_content["answer"], "test result")
            self.assertIn("仅查询", json.loads(self.calls[-1].content)["query"])
        self.assertEqual(len(self.calls), len(MEITUAN))
        resources = await self.client.list_resources()
        uri = "skill://meituan-travel/SKILL.md"
        self.assertIn(uri, [str(x.uri) for x in resources])
        skill = (await self.client.read_resource(uri))[0].text
        for name in MEITUAN:
            self.assertIn(name, skill)

    async def test_personal(self):
        os.environ.update(
            MEITUAN_COUPON_TOKEN="test-token", MEITUAN_COUPON_SCENE="test-scene"
        )
        self.assertTrue(
            (
                await self.client.call_tool(
                    "meituan_claim_coupons", {}, raise_on_error=False
                )
            ).is_error
        )
        self.assertFalse(self.calls)
        self.answer = {"code": 0}
        self.assertTrue(
            (
                await self.client.call_tool("meituan_coupon_status", {})
            ).structured_content["verified"]
        )
        self.assertEqual(self.calls[-1].url.host, "peppermall.meituan.com")
        self.answer = {
            "code": 200,
            "data": {
                "couponList": [
                    {
                        "couponValue": 123,
                        "priceLimit": 3000,
                        "couponEndTime": 1800000000000,
                        "private": "ignored",
                    }
                ]
            },
        }
        result = (
            await self.client.call_tool(
                "meituan_claim_coupons", {"confirm_claim": True}
            )
        ).structured_content
        self.assertEqual(self.calls[-1].url.host, "media.meituan.com")
        self.assertEqual(result["coupons"][0]["discount_cny"], 1.23)
        self.assertNotIn("private", str(result))
        self.answer = {"code": 1014, "data": {"activityLink": "https://example.com"}}
        result = (
            await self.client.call_tool(
                "meituan_claim_coupons", {"confirm_claim": True}
            )
        ).structured_content
        self.assertTrue(result["already_claimed_today"])
        self.assertNotIn("activity_link", result)
        with patch.object(server, "_errands_run", return_value={"places": []}) as run:
            await self.client.call_tool(
                "meituan_errands_search", {"city": "北京", "keyword": "烤鸭"}
            )
            run.assert_called_once_with(
                "search_poi", "--keyword", "烤鸭", "--city", "北京"
            )
            await self.client.call_tool("meituan_errands_status", {})
            run.assert_called_with("confirm_auth")

    async def test_dining(self):
        os.environ["MEITUAN_DINING_TOKEN"] = "private-session-test"
        self.answer = {
            "success": True,
            "code": 200,
            "data": {"cityId": 10, "lat": 31.2, "lng": 121.4},
        }
        result = await self.client.call_tool(
            "meituan_dining_location", {"landmark": "上海天平路"}
        )
        self.assertEqual(self.calls[-1].url.host, "click.meituan.com")
        self.assertNotIn("private-session-test", str(self.calls[-1].content))
        center = result.structured_content["center"]
        with patch.object(server, "_dining_run", return_value={"deals": []}) as runner:
            await self.client.call_tool(
                "meituan_dining_deals",
                {"keyword": "本帮菜", "city_id": 10, "center": center},
            )
            self.assertEqual(runner.call_args.args[0], "search")
            self.assertEqual(runner.call_args.args[1]["token"], "private-session-test")
            await self.client.call_tool("meituan_dining_trends", {"city_id": 10})
            self.assertEqual(runner.call_args.args, ("trends", {"city_id": "10"}))
            r = await self.client.call_tool(
                "meituan_dining_deals",
                {"keyword": "test", "city_id": 10, "center": center, "radius_km": -3},
                raise_on_error=False,
            )
            self.assertTrue(r.is_error)
            self.assertEqual(runner.call_count, 2)

    async def test_xhs(self):
        os.environ["SOCIALDATAX_API_KEY"] = "secret-fake-key"
        with patch.object(server, "Client") as client:
            service = client.return_value.__aenter__.return_value
            response = service.call_tool.return_value
            response.is_error = False
            response.structured_content = {
                "items": [
                    {
                        "author": "remove",
                        "note_url": "https://www.xiaohongshu.com/explore/abcd?xsec_token=remove",
                        "title": "dining",
                    }
                ],
                "points": {"cost": 10},
            }
            for tool, params, provider in [
                ("xhs_search_notes", {"keyword": "上海"}, "xhs_search_notes"),
                (
                    "xhs_note_detail",
                    {"note_id": "abc123"},
                    "xhs_get_note_detail_by_note_id",
                ),
                (
                    "xhs_note_comments",
                    {"note_id": "abc123"},
                    "xhs_get_note_comments_by_note_id",
                ),
                (
                    "xhs_comment_replies",
                    {"note_id": "abc123", "comment_id": "abc456"},
                    "xhs_get_note_sub_comments_by_comment_id",
                ),
            ]:
                result = await self.client.call_tool(tool, params)
                self.assertEqual(service.call_tool.call_args.args[0], provider)
                self.assertNotIn("remove", str(result.structured_content))
                self.assertEqual(
                    result.structured_content["data"]["points"]["cost"], 10
                )
            response.structured_content = {"description": "secret-fake-key"}
            r = await self.client.call_tool(
                "xhs_note_detail", {"note_id": "abc123"}, raise_on_error=False
            )
            self.assertTrue(r.is_error)
            self.assertNotIn("secret-fake-key", str(r))

    async def test_saojie_priority(self):
        os.environ["AMAP_WEB_SERVICE_KEY"] = "test-amap"
        args = {"location": "121.437969,31.203146", "city_pinyin": "shanghai"}
        with patch.object(server, "Client") as client:
            remote = client.return_value.__aenter__.return_value
            result = remote.call_tool.return_value
            result.content = []
            result.structured_content = {
                "pois": [
                    {"id": "AB1", "name": "Example", "address": "Street 1", "rank": 1}
                ]
            }
            res = (
                await self.client.call_tool("maps_saojie_nearby", args)
            ).structured_content
            remote.call_tool.assert_awaited_once_with(
                "maps_around_search",
                {
                    "location": args["location"],
                    "keywords": "美食",
                    "radius": "3000",
                    "strategy": 1,
                },
            )
            self.assertEqual(
                res["candidates"],
                [{"id": "AB1", "name": "Example", "address": "Street 1"}],
            )
            self.assertFalse(res["rank_verified"])
            self.assertEqual(
                res["amap_board_links"]["food"],
                "https://www.amap.com/ranking/shanghai/food",
            )
            result.structured_content = {"pois": []}
            empty = (
                await self.client.call_tool(
                    "maps_saojie_nearby", {"location": args["location"]}
                )
            ).structured_content
            self.assertEqual(empty["count"], 0)
            self.assertNotIn("food", empty["amap_board_links"])
            for bad in [
                {"location": "31,121"},
                {"location": "not,coordinates"},
                {"city_pinyin": "a/../../b"},
                {"radius_m": -1},
            ]:
                invalid = await self.client.call_tool(
                    "maps_saojie_nearby", args | bad, raise_on_error=False
                )
                self.assertTrue(invalid.is_error)
            self.assertEqual(remote.call_tool.await_count, 2)
            result.structured_content = {"error": "rate limit"}
            self.assertTrue(
                (
                    await self.client.call_tool(
                        "maps_saojie_nearby", args, raise_on_error=False
                    )
                ).is_error
            )

    async def test_board_import_and_scope(self):
        def item(pos):
            return {
                "@type": "ListItem",
                "position": pos,
                "item": {"@type": "Place", "name": f"Test {pos}"},
            }

        board = {
            "@type": "ItemList",
            "name": "测试市2025榜",
            "url": "https://www.amap.com/ranking/test/food",
            "itemListElement": [item(5), item(2)],
        }

        async def run(**kwargs):
            return await self.client.call_tool(
                "maps_saojie_board",
                {"city_pinyin": "test"} | kwargs,
                raise_on_error=False,
            )

        disabled = await run()
        self.assertEqual(
            disabled.structured_content["status"], "authorization_required"
        )
        supplied = await run(supplied_itemlist=json.dumps(board), limit=1)
        self.assertEqual(
            supplied.structured_content["entries"], [{"position": 2, "name": "Test 2"}]
        )
        self.assertEqual(supplied.structured_content["published_count"], 2)
        self.assertEqual(supplied.structured_content["edition_year"], 2025)
        for bad in [
            {"url": "https://www.amap.com/ranking/shenzhen/food"},
            {"itemListElement": [item(1), item(1)]},
            {"itemListElement": [item(None)]},
            {"itemListElement": []},
        ]:
            self.assertTrue(
                (await run(supplied_itemlist=json.dumps(board | bad))).is_error
            )
        self.assertTrue(
            (
                await run(district_adcode="440303", supplied_itemlist=json.dumps(board))
            ).is_error
        )
        self.assertFalse(self.calls)

    async def test_board_public_preview(self):
        os.environ["AMAP_BOARD_WEB_AUTHORIZED"] = "1"
        title = "Test 2025"
        url = "https://www.amap.com/ranking/test/food/440303"
        board = {
            "@type": "ItemList",
            "name": title,
            "url": url,
            "itemListElement": [
                {
                    "@type": "ListItem",
                    "position": 3,
                    "item": {"@type": "Place", "name": "Tea &amp; Co"},
                }
            ],
        }
        html = (
            '<script type="application/ld+json">'
            + json.dumps(board)
            + '</script><a href="/place/ABCDE" class="poi-card"><div class="poi-name">Tea &amp; Co</div><span class="detail-text">全年综合分4.5</span></a>本榜单共有 <strong>12</strong> 个地点，当前仅展示前 <strong>1</strong> 个'
        )

        async def mock(transport, request):
            self.calls.append(request)
            return httpx.Response(self.code, html=html, request=request)

        with patch.object(httpx.AsyncHTTPTransport, "handle_async_request", mock):

            async def run(**kwargs):
                return await self.client.call_tool(
                    "maps_saojie_board",
                    {"city_pinyin": "test", "district_adcode": "440303"} | kwargs,
                    raise_on_error=False,
                )

            r = (await run()).structured_content
            self.assertEqual(
                r["entries"],
                [
                    {
                        "position": 3,
                        "name": "Tea & Co",
                        "annual_score": "4.5",
                        "poi_id": "ABCDE",
                    }
                ],
            )
            self.assertEqual(r["board_total"], 12)
            self.assertTrue(r["partial"])
            self.assertEqual(str(self.calls[0].url), url)
            self.assertNotIn("authorization", self.calls[0].headers)
            self.assertTrue((await run(city_pinyin="../other")).is_error)
            self.assertTrue((await run(category="x")).is_error)
            self.assertEqual(len(self.calls), 1)
            html = html.replace(url, "https://www.amap.com/ranking/test")
            self.assertTrue((await run(district_adcode=None)).is_error)
            html += '<a class="adcode-filter-tab active" href="/ranking/test/shop" data-adcode="all"></a>'
            self.assertTrue((await run(district_adcode=None)).is_error)
            self.assertTrue((await run()).is_error)
            shop = await run(district_adcode=None, category="shop")
            self.assertEqual(
                shop.structured_content["url"], "https://www.amap.com/ranking/test/shop"
            )
            html = "<html>no board</html>"
            self.assertTrue((await run()).is_error)
            self.code = 403
            self.assertTrue((await run()).is_error)

    async def test_social_routes(self):
        os.environ["SOCIALDATAX_API_KEY"] = "fake-test-key"
        self.answer = {
            "items": [
                {
                    "is_ad": True,
                    "title": "品牌合作",
                    "author": {"name": "sample"},
                    "ip_location": "hidden",
                }
            ],
            "points": {"cost": 10},
        }
        for p, routes in server._SOCIAL_ROUTES.items():
            ref = {
                "wechat": "https://mp.weixin.qq.com/s/ab",
                "zhihu": "https://www.zhihu.com/question/1",
            }.get(p, "123")
            creator = "https://www.zhihu.com/people/test" if p == "zhihu" else "creator"
            for op, path in routes.items():
                name, args = {
                    "search": ("search", {"keyword": "茶"}),
                    "detail": ("detail", {"reference": ref}),
                    "comments": (
                        "comments",
                        {"reference": ref, "object_nonce_id": "nonce"},
                    ),
                    "replies": (
                        "replies",
                        {
                            "reference": ref,
                            "object_nonce_id": "nonce",
                            "comment_object_type": 1,
                            "comment_id": "222",
                        },
                    ),
                    "profile": ("creator_profile", {"reference": creator}),
                    "posts": ("creator_posts", {"reference": creator}),
                    "creators": ("creator_search", {"keyword": "茶"}),
                    "hot": ("trending", {}),
                }[op]
                response = await self.client.call_tool(
                    "social_" + name, {"platform": p, **args}
                )
                req = self.calls[-1]
                self.assertEqual(req.url.path, "/socialdatax/api/v1/" + path)
                self.assertEqual(req.url.host, "mcp.socialdatax.com")
                self.assertEqual(req.headers["Authorization"], "Bearer fake-test-key")
                data = response.structured_content["data"]["items"][0]
                self.assertNotIn("ip_location", data)
                if op in ("comments", "replies"):
                    self.assertNotIn("author", data)
                if op == "search":
                    self.assertEqual(
                        data["promotion_signals"]["provider_flags"], ["is_ad"]
                    )
        self.assertEqual(len(self.calls), 62)

    async def test_social_controls(self):
        os.environ["SOCIALDATAX_API_KEY"] = "fake-test-key"
        batch = {
            "city": "上海",
            "city_pinyin": "shanghai",
            "branch": "面馆",
            "platforms": ["xhs", "douyin"],
        }
        for name, args in [
            ("social_search", {"platform": "xhs", "keyword": "茶", "max_points": 9}),
            ("social_comments", {"platform": "channels", "reference": "123"}),
            (
                "social_detail",
                {"platform": "wechat", "reference": "https://example.org/"},
            ),
            ("social_resolve_xhs", {"link": "https://example.org/"}),
            ("social_transcript_submit", {"platform": "douyin", "source_id": "123"}),
            ("restaurant_research", batch),
            (
                "restaurant_research",
                batch | {"platforms": ["xhs", "xhs"], "max_points": 20},
            ),
        ]:
            self.assertTrue(
                (await self.client.call_tool(name, args, raise_on_error=False)).is_error
            )
        self.assertFalse(self.calls)
        self.answer = {"balance": 109}
        self.assertEqual(
            (await self.client.call_tool("social_balance", {})).structured_content[
                "standard_calls"
            ],
            10,
        )
        self.assertEqual(self.calls[-1].method, "GET")
        self.answer = {"share_user_info": "private", "note_info": {"note_id": "abc"}}
        r = await self.client.call_tool(
            "social_resolve_xhs", {"link": "https://xhslink.com/a?private=1"}
        )
        self.assertNotIn(
            "private", str(r.structured_content) + str(self.calls[-1].content)
        )
        self.answer = {"job_id": "tr_123", "status": "pending"}
        await self.client.call_tool(
            "social_transcript_submit",
            {"platform": "douyin", "source_id": "123", "confirm_charge": True},
        )
        await self.client.call_tool("social_transcript_status", {"job_id": "tr_123"})
        self.assertTrue(self.calls[-1].url.path.endswith("/get"))
        self.answer = {"balance": 10}
        self.assertTrue(
            (
                await self.client.call_tool(
                    "restaurant_research",
                    batch | {"max_points": 20},
                    raise_on_error=False,
                )
            ).is_error
        )
        self.answer = {"balance": 25, "items": [{"title": "sample"}]}
        with (
            patch.object(
                server,
                "meituan_restaurant_details",
                side_effect=server.ToolError("unavailable"),
            ),
            patch.object(server, "maps_saojie_board", return_value={"board": "test"}),
        ):
            r = await self.client.call_tool(
                "restaurant_research", batch | {"max_points": 20}
            )
            self.assertTrue(r.structured_content["sources"]["meituan"]["unavailable"])
            self.assertEqual(
                r.structured_content["sources"]["xhs"]["items"][0]["title"], "sample"
            )
        self.answer = {"error": "fake-test-key"}
        r = await self.client.call_tool("social_balance", {}, raise_on_error=False)
        self.assertTrue(r.is_error)
        self.assertNotIn("fake-test-key", str(r))

    async def test_live_reference_forms(self):
        self.assertEqual(
            server._ref("wechat", "http://mp.weixin.qq.com/s?x=1"),
            {"url": "https://mp.weixin.qq.com/s?x=1"},
        )
        self.assertEqual(
            server._ref("channels", "abc/xyz+123="),
            {"encrypted_object_id": "abc/xyz+123="},
        )
        r = await self.client.call_tool(
            "social_resolve_xhs",
            {
                "link": "https://www.xiaohongshu.com/explore/"
                + "a" * 24
                + "?private=1",
                "max_points": 0,
            },
        )
        self.assertEqual(r.structured_content["note_info"]["note_id"], "a" * 24)
        self.assertFalse(self.calls)

    async def test_dining_exact_match(self):
        os.environ["MEITUAN_DINING_TOKEN"] = "fake-test-key"
        item = server._dining_listing(
            {
                "productId": "001",
                "poiId": "234",
                "productName": "Test",
                "salePrice": 78,
                "originalPrice": "120.50",
                "purchaseUrl": "https://example.org",
                "dishList": [{"dishName": "Soup", "quantity": 1, "token": "private"}],
                "reservationRequired": False,
            }
        )
        self.assertNotIn("private", str(item))
        self.assertNotIn("purchaseUrl", item)
        args = {
            "product_id": "001",
            "poi_id": "234",
            "city_id": 10,
            "center": POINT,
            "keyword": "云南菜",
        }
        with patch.object(
            server, "_dining_run", return_value={"deals": [item]}
        ) as mock:
            result = (
                await self.client.call_tool("meituan_dining_deal_detail", args)
            ).structured_content
            self.assertEqual(result["deal"]["saving_from_list_price_cny"], "42.50")
            self.assertNotIn("reservations", result["missing_top_level_fields"])
            self.assertIn("blackouts", result["missing_top_level_fields"])
            for change in ({"poi_id": "567"}, {"product_id": "1"}):
                self.assertTrue(
                    (
                        await self.client.call_tool(
                            "meituan_dining_deal_detail",
                            args | change,
                            raise_on_error=False,
                        )
                    ).is_error
                )
            self.assertTrue(
                all(call.args[0] == "search" for call in mock.call_args_list)
            )
