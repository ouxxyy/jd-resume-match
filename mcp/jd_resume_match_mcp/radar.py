"""Read fixed public edition files. Search terms and resume contents never enter the URL."""
from __future__ import annotations

import json
import time
from urllib.request import Request, urlopen

BASE = "https://oubacareer.com/radar/api/v1/"
ENDPOINTS = {
    "radar_daily_brief": ("daily", "查询最新完整的 AI职场雷达日报和创作者选题"),
    "radar_search_jobs_and_changes": ("jobs-diff", "在公开招聘板样本和岗位异动中按岗位、公司或地点筛选"),
    "radar_salary_benchmarks": ("salary", "查询城市与赛道明薪样本、中位数和分位数"),
}
TOOLS = [{"name": name, "description": desc, "inputSchema": {
    "type": "object", "properties": {"query": {"type":"string","maxLength":160,"description":"本地过滤关键词，可留空"},
                                      "limit":{"type":"integer","minimum":1,"maximum":30,"default":8}},
    "additionalProperties":False}} for name, (_,desc) in ENDPOINTS.items()]
_cache = {}

def read(endpoint):
    entry = _cache.get(endpoint)
    if entry and time.monotonic()-entry[0]<300:
        return entry[1]
    url=BASE+endpoint+".json"
    with urlopen(Request(url,headers={"User-Agent":"ai-career-radar-mcp/0.2"}),timeout=10) as response:
        payload=response.read(5_000_001)
    if len(payload)>5_000_000: raise ValueError("公开数据超过读取上限")
    value=json.loads(payload)
    if not isinstance(value,dict) or not value.get("date"): raise ValueError("公开期刊格式异常")
    _cache[endpoint]=(time.monotonic(),value)
    return value

def query(name,args):
    if not isinstance(args,dict) or set(args)-{"query","limit"}: raise ValueError("支持 query 和 limit 两个参数")
    term=args.get("query","");limit=args.get("limit",8)
    if not isinstance(term,str) or len(term)>160 or type(limit) is not int or not 1<=limit<=30:
        raise ValueError("query 最多 160 个字符，limit 须为 1–30 的整数")
    words=term.casefold().split()
    data=read(ENDPOINTS[name][0])
    result={k:data[k] for k in ("date","_license","through","permalink") if k in data}
    def select(rows):
        return [row for row in rows if all(w in json.dumps(row,ensure_ascii=False).casefold() for w in words)][:limit]
    if name=="radar_daily_brief":
        result["events"]=[{**item,"evidence":item.get("evidence",[])[:3]} for item in select(data["events"])]
        result["topics"]=select(data["topics"])
    elif name=="radar_search_jobs_and_changes":
        result["jobs"]=select(data["jobs"])
        result["changes"]=select(data["changes"])
    else:
        market=data["market"]
        result["all_sample"]={k:market[k] for k in ("total_jobs","jobs_with_salary","monthly_samples","overall_median_monthly_cny")}
        result["cities"]=select(market["city_stats"])
        result["sectors"]=select(market["sector_stats_public"])
    return result
