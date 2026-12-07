"""一次性：data/deals.json + deals_en.json → content/deals/<id>.md（2026-12-07 全站进 Pages CMS）。
已有文件不覆盖。字段名与 .pages.yml「条目」表单、md_deals.py 一致；表单外的 value_num/source/source_en/verified 也写上，
保证 md_deals 回读后 deals.json 不变。"""
import json, sys
from pathlib import Path
import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_site import is_backlogged_deal, value_tier  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "content" / "deals"

class D(yaml.SafeDumper):
    pass
def _str(d, s):
    return d.represent_scalar("tag:yaml.org,2002:str", s, style="|" if "\n" in s else None)
D.add_representer(str, _str)

def main():
    deals = json.loads((ROOT / "data/deals.json").read_text())
    en = json.loads((ROOT / "data/deals_en.json").read_text())
    n = 0
    for d in deals:
        p = OUT / f"{d['id']}.md"
        if p.exists():
            continue
        e = en.get(d["id"], {})
        m = {"title": d["title"], "url": d["id"], "category": d["category"], "link": d["url"], "domain": d.get("domain", ""),
             "brand": d.get("brand", ""), "aff_url": d.get("aff_url", ""),
             "value": d["value"], "value_num": d.get("value_num"), "cost": d["cost"],
             "highlight": d["highlight"], "regions": d["regions"]}
        # 排序字段（2026-12-08）：价值档 / 刚需 / 积压难通过
        m["value_tier"] = value_tier(d)
        m["utility"] = bool(d.get("utility"))
        m["backlogged"] = is_backlogged_deal(d)
        m["reputation"] = d.get("reputation") or "normal"
        if "cn_usable" in d:
            m["cn_usable"] = "yes" if d["cn_usable"] else "no"
        for k in ("kyc_level", "kyc_note", "identity_requirement", "residency_requirement",
                  "phone_requirement", "funding_requirement", "platform_requirement", "geo_restriction"):
            if d.get(k) not in (None, "", []):
                m[k] = d[k]
        m["start"] = d.get("start", "")
        m["end"] = d.get("end", "")
        m["conditions"] = d["conditions"]
        m["steps"] = d.get("steps") or []
        m["risk"] = d["risk"]
        m["source_url"] = d.get("source_url", "")
        m["source"] = d.get("source", "")
        m["last_verified"] = d.get("last_verified", "")
        m["verified"] = bool(d.get("verified"))
        m["draft"] = False
        for k in ("title", "value", "highlight", "regions", "conditions", "risk"):
            m[k + "_en"] = e.get(k, "")
        m["body_en"] = e.get("content", "")
        m["steps_en"] = e.get("steps") or []
        m["source_en"] = e.get("source", "")
        m["brand_en"] = e.get("brand_en", "")
        m = {k: v for k, v in m.items() if v not in ("", None, []) or k in ("start", "end")}
        head = yaml.dump(m, Dumper=D, allow_unicode=True, sort_keys=False, width=10**6)
        p.write_text(f"---\n{head}---\n{d['content'].strip()}\n", encoding="utf-8")
        n += 1
    print(f"exported {n}")

if __name__ == "__main__":
    main()
