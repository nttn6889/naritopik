#!/usr/bin/env python3
"""Lấy lịch thi TOPIK tại Việt Nam của IIG Việt Nam → data/lich-thi-vn.json

  python3 tools/lich_thi_vn.py          # ghi (chỉ khi dữ liệu đổi)
  python3 tools/lich_thi_vn.py --thu    # chỉ in

Nguồn: https://online.iigvietnam.com/lich-thi-tieng-han (trang JS, dữ liệu ở api/content/topik-schedule).
GIỮ lịch cũ: kỳ không còn trên trang IIG vẫn ở lại trong data (cô 29/11); kỳ mới ghi ngày phát hiện ở "them".
Lỗi mạng / đọc ra 0 kỳ → thoát lỗi, không ghi đè.
"""
import json, re, sys, time, datetime, pathlib, urllib.request

API = "https://online.iigvietnam.com/api/content/topik-schedule"
SITE = "https://online.iigvietnam.com"
OUT = pathlib.Path(__file__).resolve().parent.parent / "data" / "lich-thi-vn.json"


def tai():
    for i in range(6):
        try:
            req = urllib.request.Request(API, headers={"User-Agent": "Mozilla/5.0"})
            return json.load(urllib.request.urlopen(req, timeout=40))["data"]
        except Exception as e:
            print("Thử lại:", e)
            time.sleep(3 + 2 * i)
    sys.exit("Không tải được lịch IIG")


def doi(r):
    m = re.search(r"(\d+)\s*$", r["name"])
    loai = "IBT" if r.get("group") == "IBT" or "IBT" in r["name"] else "PBT"
    if not m or not r.get("examDate"):
        return None
    link = r.get("detailUrl") or ""
    if link.startswith("/"):
        link = SITE + link
    return {"loai": loai, "ky": int(m[1]), "thi": r["examDate"], "diem": r.get("resultDate") or None,
            "dk_tu": r.get("registerStart") or None, "dk_den": r.get("registerEnd") or None, "link": link or None}


def main():
    ds = [x for x in map(doi, tai()) if x]
    if not ds:
        sys.exit("Đọc ra 0 kỳ — không ghi.")
    j = json.loads(OUT.read_text("utf-8")) if OUT.exists() else {}
    hom = datetime.date.today().isoformat()
    k = {(x["loai"], x["ky"]): x for x in j.get("ky", [])}
    for x in ds:
        cu = k.get((x["loai"], x["ky"]))
        x["them"] = cu.get("them") if cu else hom
        if not cu or cu.get("them") is None:
            x.pop("them") if cu else None
        k[(x["loai"], x["ky"])] = x
    kq = sorted(k.values(), key=lambda x: (x["loai"], x["thi"]))
    if "--thu" in sys.argv:
        for x in kq: print(x)
        return
    if json.dumps(kq, sort_keys=True, ensure_ascii=False) == json.dumps(j.get("ky"), sort_keys=True, ensure_ascii=False):
        print("Không đổi:", len(kq), "kỳ"); return
    j.update({"nguon": SITE + "/lich-thi-tieng-han", "don_vi": "IIG Việt Nam", "cap_nhat": hom, "ky": kq})
    OUT.write_text(json.dumps(j, ensure_ascii=False, indent=1) + "\n", "utf-8")
    print("Đã ghi", len(kq), "kỳ →", OUT)


main()
