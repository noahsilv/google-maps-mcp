"""Read-only public China Railway lookups. No account, persistence or ticket sales."""
import asyncio
import json
import re
import urllib.request as web
from datetime import date, datetime, timedelta, timezone
from functools import lru_cache
from typing import Annotated
from urllib.parse import urlencode

from fastmcp.exceptions import ToolError
from pydantic import Field

ROOT = "https://kyfw.12306.cn/otn/"
INDEX = "https://www.12306.cn/index/"
Station = Annotated[str, Field(pattern=r"^[A-Za-z一-鿿]{1,32}$")]
Day = Annotated[str, Field(pattern=r"^\d{4}-\d{2}-\d{2}$")]
Limit = Annotated[int, Field(ge=1, le=20)]
Code = Annotated[str, Field(pattern=r"^[A-Za-z]{3}$")]


class NoRedirect(web.HTTPRedirectHandler):
    def redirect_request(self, *args):
        return None


def session():
    return web.build_opener(NoRedirect(), web.HTTPCookieProcessor())


def read(client, url, params=None):
    if params:
        url += "?" + urlencode(params)
    req = web.Request(url, headers={"Accept-Language": "zh-CN,zh;q=0.9"})
    with client.open(req, timeout=18) as res:
        raw = res.read(2_000_001)
        if res.status != 200 or len(raw) > 2_000_000:
            raise ValueError
        return raw.decode("utf-8-sig")


def data(client, url, params):
    result = json.loads(read(client, url, params))
    if result.get("status") is False or result.get("httpstatus", 200) != 200:
        raise ValueError
    return result["data"]


async def lookup(fn, *args):
    try:
        async with asyncio.timeout(65):
            result = await asyncio.to_thread(fn, *args)
        if len(json.dumps(result, ensure_ascii=False).encode()) > 64000:
            raise ValueError
        return {"source": "12306", "result": result}
    except ToolError:
        raise
    except Exception:
        raise ToolError("12306 lookup unavailable or response changed. Check 12306 directly.") from None


def today():
    return datetime.now(timezone(timedelta(hours=8))).date()


def check_date(day):
    try:
        delta = (date.fromisoformat(day) - today()).days
    except ValueError:
        delta = -1
    if not 0 <= delta <= 14:
        raise ToolError("Use a valid date from today through 14 days ahead in China.")


@lru_cache(maxsize=1)
def directory():
    client = session()
    path = re.search(r"script/core/common/station_name[\w.-]*\.js", read(client, INDEX))[0]
    rows = {}
    for entry in read(client, INDEX + path).split("@")[1:]:
        f = entry.split("|")
        if len(f) >= 8 and re.fullmatch("[A-Z]{3}", f[2]):
            rows[f[2]] = dict(code=f[2], name=f[1], pinyin=f[3], city=f[7])
    if not rows:
        raise ValueError
    return rows


def resolve(name, city=False):
    rows = directory()
    if not city and name.upper() in rows:
        return rows[name.upper()]
    hits = [r for r in rows.values() if name == (r["city"] if city else r["name"])
            or (not city and name.lower() == r["pinyin"])]
    if city:
        hits.sort(key=lambda r: r["name"] != name)
        return hits[:80]
    if len(hits) != 1:
        raise ToolError("Unknown or ambiguous station. Use an exact name or telecode.")
    return hits[0]


def fares(row):
    prices = {}
    for key, amount, count in re.findall(r"([A-Za-z0-9])([0-9]{5})([0-9]{4})", row[39]):
        prices["W" if int(count) >= 3000 else key] = int(amount) / 10
    seats = {}
    for key, i, label in (("O",30,"second"),("M",31,"first"),("9",32,"business"),
                          ("1",29,"hard_seat"),("3",28,"hard_sleeper"),("4",23,"soft_sleeper"),
                          ("W",26,"standing")):
        if row[i] and row[i] != "--":
            seats[label] = {"availability": row[i], "cny": prices.get(key)}
    return seats


def tickets(day, origin, destination, limit, start_hour, end_hour, transfer=False):
    check_date(day)
    a, b = resolve(origin)["code"], resolve(destination)["code"]
    if a == b or start_hour >= end_hour:
        raise ToolError("Use distinct stations and an increasing departure window.")
    client = session()
    if transfer:
        return transfers(client, day, a, b, limit)
    page = read(client, ROOT + "leftTicket/init")
    path = re.search(r"""CLeftTicketUrl\s*=\s*['"](leftTicket/query[A-Za-z]?)['"]""", page)[1]
    rows = data(client, ROOT + path, {
        "leftTicketDTO.train_date": day, "leftTicketDTO.from_station": a,
        "leftTicketDTO.to_station": b, "purpose_codes": "ADULT"
    })["result"]
    if not isinstance(rows, list):
        raise ValueError
    result = []
    for item in rows:
        r = item.split("|")
        if len(r) < 40:
            raise ValueError
        if (r[6], r[7]) == (a, b) and start_hour <= int(r[8][:2]) < end_hour:
            result.append(dict(train=r[3], depart=r[8], arrive=r[9], duration=r[10],
                               sale_flag=r[11], seats=fares(r)))
    return dict(date=day, origin=a, destination=b, trains=sorted(result, key=lambda r: r["depart"])[:limit])


def stops(train, day):
    check_date(day)
    client = session()
    hits = data(client, "https://search.12306.cn/search/v1/train/search",
                {"keyword": train, "date": day.replace("-", "")})
    hit = next((r for r in hits if r["station_train_code"] == train), None)
    if not hit:
        raise ToolError("Train not found on this origin date.")
    read(client, ROOT + "leftTicket/init")
    rows = data(client, ROOT + "queryTrainInfo/query", {
        "leftTicketDTO.train_no": hit["train_no"], "leftTicketDTO.train_date": day})["data"]
    return [{k: r.get(k) for k in ("station_name", "arrive_time", "start_time", "arrive_day_str")}
            for r in rows[:100]]


def transfers(client, day, a, b, limit):
    page = read(client, ROOT + "lcQuery/init")
    path = re.search(r"""lc_search_url\s*=\s*['"](/lcquery/query[A-Za-z]?)['"]""", page)[1]
    rows = data(client, "https://kyfw.12306.cn" + path, {
        "train_date": day, "from_station_telecode": a, "to_station_telecode": b,
        "middle_station": "", "result_index": "0", "can_query": "Y", "isShowWZ": "N",
        "purpose_codes": "00", "channel": "E"})["middleList"]
    keys = ("station_train_code", "from_station_name", "to_station_name", "start_time",
            "arrive_time", "start_train_date", "lishi", "ze_num")
    return [[{k: leg.get(k) for k in keys} for leg in row["fullList"]]
            for row in rows[:limit] if len(row["fullList"]) == 2]

