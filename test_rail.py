import unittest
from datetime import date
from unittest.mock import patch

from fastmcp import Client

import rail
from server import mcp


class RailTests(unittest.IsolatedAsyncioTestCase):
    async def asyncSetUp(self):
        self.client = await self.enterAsyncContext(Client(mcp))
        self.enterContext(patch.object(rail, "today", return_value=date(2026, 12, 23)))
        self.enterContext(patch.object(rail, "directory", return_value={
            "VNP": dict(code="VNP", name="北京南", city="北京", pinyin="beijingnan"),
            "AOH": dict(code="AOH", name="上海虹桥", city="上海", pinyin="shanghaihongqiao"),
        }))
        self.read = self.enterContext(patch.object(rail, "read"))
        self.args = dict(date="2026-12-26", origin="北京南", destination="AOH")

    async def call(self, tool, **args):
        reply = await self.client.call_tool("rail12306_" + tool, args)
        return reply.structured_content

    async def test_directory_and_date(self):
        self.assertEqual((await self.call("date"))["date"], "2026-12-23")
        self.assertEqual((await self.call("station", station="beijingnan"))["result"]["code"], "VNP")
        self.assertEqual((await self.call("city_stations", city="上海"))["result"][0]["code"], "AOH")

    async def test_tickets(self):
        r = [""] * 40
        r[0] = "private-upstream-field"
        r[3] = "G11"
        r[6:12] = ["VNP", "AOH", "10:03", "14:39", "04:36", "Y"]
        r[30], r[39] = "有", "O066100011O066103000"
        self.read.return_value = "var CLeftTicketUrl = 'leftTicket/queryG';"
        with patch.object(rail, "data", return_value={"result": ["|".join(r)]}) as api:
            reply = await self.call("tickets", **self.args)
            self.assertNotIn(r[0], str(reply))
            self.assertEqual(reply["result"]["trains"][0]["seats"]["second"]["cny"], 661)
            self.assertEqual(api.call_args.args[1], rail.ROOT + "leftTicket/queryG")
            self.assertFalse((await self.call("tickets", **self.args, end_hour=10))["result"]["trains"])

    async def test_transfers_and_stops(self):
        self.read.return_value = "var lc_search_url = '/lcquery/queryG';"
        with patch.object(rail, "data", side_effect=[
            {"middleList": [{"fullList": [{"station_train_code": "G1"}, {"station_train_code": "G2"}]}]},
            [{"station_train_code": "G11", "train_no": "internal"}],
            {"data": [{"station_name": "北京南"}]},
        ]):
            self.assertEqual(len((await self.call("transfers", **self.args))["result"][0]), 2)
            self.assertEqual((await self.call("stops", train="G11", date=self.args["date"]))["result"][0]["station_name"], "北京南")

    async def test_reject_bad_input_and_upstream(self):
        for change in ({"date": "2027-01-30"}, {"limit": 50}, {"origin": "https://invalid"}, {"destination": "VNP"}):
            r = await self.client.call_tool("rail12306_tickets", self.args | change, raise_on_error=False)
            self.assertTrue(r.is_error)
        self.read.assert_not_called()
        self.read.side_effect = ["CLeftTicketUrl = 'https://invalid'", ValueError("private")]
        for _ in range(2):
            r = await self.client.call_tool("rail12306_tickets", self.args, raise_on_error=False)
            self.assertTrue(r.is_error)
            self.assertNotIn("private", str(r.content))
        self.assertIsNone(rail.NoRedirect().redirect_request())

