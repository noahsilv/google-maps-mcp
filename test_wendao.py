"""Offline checks through the FastMCP client."""
import json
import os
import unittest
from unittest.mock import patch

import httpx
from fastmcp import Client

import server


class WendaoTests(unittest.IsolatedAsyncioTestCase):
    async def asyncSetUp(self):
        self.requests = []
        self.key = "fake-private-test-key"
        self.enterContext(patch.dict(os.environ, {"CTRIP_WENDAO_API_TOKEN": self.key}))
        self.response = httpx.Response(200, json={"result": "上海 ¥539"})

        def handler(request):
            self.requests.append(request)
            return self.response

        client = httpx.AsyncClient
        self.enterContext(patch.object(
            server.httpx, "AsyncClient",
            side_effect=lambda **kw: client(transport=httpx.MockTransport(handler), **kw),
        ))
        self.client = await self.enterAsyncContext(Client(server.mcp))

    async def test_discovery_and_requests(self):
        tools = {t.name: t for t in await self.client.list_tools()}
        self.assertIn("meituan_hotels", tools)
        for name in ["ctrip_hotels","ctrip_flights","ctrip_trains","ctrip_attractions","ctrip_activities","ctrip_events","ctrip_wendao"]:
            self.assertTrue(tools[name].annotations.readOnlyHint)
            self.assertEqual(list(tools[name].inputSchema["properties"]), ["query"])
            self.response = httpx.Response(200, text="上海 ¥539")
            result = await self.client.call_tool(name, {"query": "上海"})
            self.assertIn("上海", str(result.content))
            self.assertNotIn(self.key, str(result.content))
            if name == "ctrip_flights":
                self.assertIn("assumed inclusive", str(result.content))
                self.assertIn("add only excluded fees", str(result.content))
            else:
                self.assertNotIn("fare_guidance", str(result.content))
            request = self.requests.pop()
            self.assertEqual(request.method, "POST")
            self.assertEqual(str(request.url), "https://wendao-skill-prod.ctrip.com/skill/query")
            body = json.loads(request.content)
            self.assertEqual(body["token"], self.key)
            self.assertEqual(body["source"], "github")
            self.assertIn("上海", body["query"])
            self.assertNotIn("authorization", request.headers)
        self.assertFalse(self.requests)

    async def test_json(self):
        result = await self.client.call_tool("ctrip_hotels", {"query": "上海"})
        self.assertIn("上海", str(result.content))

    async def test_fail_closed(self):
        for status, text in [(403, self.key), (429, self.key), (500, self.key),
                             (302, ""), (200, self.key), (200, ""), (200, "{"),
                             (200, "x" * (server.LIMIT + 1))]:
            self.response = httpx.Response(status, text=text, headers={"Location": "https://example.org"})
            result = await self.client.call_tool("ctrip_trains", {"query": "上海"}, raise_on_error=False)
            self.assertTrue(result.is_error)
            self.assertNotIn(self.key, str(result.content))
            self.assertEqual(len(self.requests), 1)
            self.requests.clear()

    async def test_invalid_request(self):
        for query in ["", "x" * 301, "下单", "https://example.org", "a@b.com"]:
            result = await self.client.call_tool("ctrip_events", {"query": query}, raise_on_error=False)
            self.assertTrue(result.is_error)
        os.environ.pop("CTRIP_WENDAO_API_TOKEN")
        result = await self.client.call_tool("ctrip_events", {"query": "上海"}, raise_on_error=False)
        self.assertTrue(result.is_error)
        self.assertFalse(self.requests)

    async def test_markdown_and_nested_results(self):
        for body in (
            "\ufeff\u200b🚄 **上海**",
            "<br/>上海",
            "<https://m.ctrip.com/> 上海",
            "[上海](https://m.ctrip.com/)",
            "<think>discard</think>上海",
            json.dumps({"data": {"result": {"text": "上海"}}, "meta": "discard"}),
            json.dumps({"result": "上海", "data": {"trace": "discard"}}),
        ):
            self.response = httpx.Response(
                200, text=body, headers={"Content-Type": "application/json"}
            )
            result = await self.client.call_tool("ctrip_trains", {"query": "上海"})
            self.assertIn("上海", str(result.content))
            self.assertNotIn("discard", str(result.content))

    async def test_sanitized_shape_errors(self):
        for body, reason in (
            ("<html>private</html>", "web page"),
            ("<script>private</script>", "web page"),
            ("<think>private", "invalid markup"),
            ('{"message":"private"}', "lacks supported"),
            ('{"code":403,"result":"private"}', "authorization"),
            ('{"success":false,"result":"private"}', "error envelope"),
            (json.dumps({"result": self.key + " private"}), "withheld"),
            ("\ufeff\u200b", "empty answer"),
        ):
            self.response = httpx.Response(200, text=body)
            result = await self.client.call_tool(
                "ctrip_trains", {"query": "上海"}, raise_on_error=False
            )
            self.assertTrue(result.is_error)
            self.assertIn(reason, str(result.content))
            self.assertNotIn("private", str(result.content))
