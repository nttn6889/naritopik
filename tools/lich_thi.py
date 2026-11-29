#!/usr/bin/env python3
"""Lấy lịch thi TOPIK chính thức từ topik.go.kr → data/lich-thi.json (bản chép từ kho nari-giaoan; build.py sinh trang /lich-thi-topik/)

  python3 tools/lich_thi.py            # ghi lich-thi/data.json (chỉ ghi khi dữ liệu đổi)
  python3 tools/lich_thi.py --thu      # chỉ in ra, không ghi

Nguồn: https://www.topik.go.kr/TWGUID/TWGUID0020.do (bảng "시험일정": PBT / IBT / Nói).
Máy chủ hay ngắt kết nối → thử lại nhiều lần. Không lấy được / đọc ra 0 kỳ thì thoát lỗi, KHÔNG ghi đè dữ liệu cũ.
Giờ trong bảng là giờ Hàn Quốc (KST).
"""
import json, re, sys, time, html, subprocess, datetime, pathlib

URL = "https://www.topik.go.kr/TWGUID/TWGUID0020.do"
OUT = pathlib.Path(__file__).resolve().parent.parent / "data" / "lich-thi.json"
LOAI = {"토픽 PBT": "PBT", "토픽 IBT": "IBT", "토픽 말하기평가": "NOI"}

def tai():
    for i in range(8):
        r = subprocess.run(["curl", "-sS", "-m", "40", "-L", "-A", "Mozilla/5.0", "-b", "timezone=Asia/Seoul", URL],
                           capture_output=True)
        if r.returncode == 0 and len(r.stdout) > 20000:
            return r.stdout.decode("utf-8", "ignore")
        time.sleep(3 + 2 * i)
    sys.exit("Không tải được trang lịch thi (thử 8 lần)")

def doc(s):
    s = re.sub(r"<(script|style)[\s\S]*?</\1>", "", s)
    return html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", s)))

def ngay(m, d, nam_goc):
    """MM.DD sau mốc nam_goc (date) → date đầu tiên >= mốc"""
    x = datetime.date(nam_goc.year, int(m), int(d))
    return x if x >= nam_goc else datetime.date(nam_goc.year + 1, int(m), int(d))

def phan_tich(t):
    pat = re.compile(r"(토픽 PBT|토픽 IBT|토픽 말하기평가)\s+제\s*(\d+)\s*회\s+(.*?)(?=토픽 PBT|토픽 IBT|토픽 말하기평가|개인정보처리방침|$)")
    ds = []
    for loai, kỳ, rest in pat.findall(t):
        rc = re.search(r"(\d{4})\.(\d\d)\.(\d\d)\s*\([^)]\)\s*~\s*(\d{4})\.(\d\d)\.(\d\d)", rest)
        if not rc: continue
        b = datetime.date(int(rc[1]), int(rc[2]), int(rc[3])); e = datetime.date(int(rc[4]), int(rc[5]), int(rc[6]))
        tail = rest[rc.end():]
        md = re.findall(r"(\d\d)\.(\d\d)\s*\([^)]\)", tail)           # ngày thi, (ngày thi 2), ngày công bố điểm
        kq = re.search(r"(\d\d)\.(\d\d)\s*\([^)]\)\s*(\d\d:\d\d)", tail)
        thi = [ngay(m, d, e) for m, d in md[:1]]
        # Bảng có thể ghi "02.20 (토) - 02.20 (toi)": lấy ngày đầu làm ngày thi
        diem = ngay(kq[1], kq[2], thi[0] if thi else e) if kq else None
        ds.append({
            "loai": LOAI[loai], "ky": int(kỳ),
            "dk_tu": b.isoformat(), "dk_den": e.isoformat(),
            "thi": thi[0].isoformat() if thi else None,
            "diem": diem.isoformat() if diem else None,
            "diem_gio": kq[3] if kq else None,
        })
    return ds

def main():
    ds = phan_tich(doc(tai()))
    if not ds: sys.exit("Đọc ra 0 kỳ — trang đổi cấu trúc? Không ghi.")
    ds.sort(key=lambda x: (x["thi"] or "", x["loai"]))
    # giữ kỳ cũ đã có trong data.json mà trang không còn liệt kê
    cu = []
    if OUT.exists():
        cu = json.loads(OUT.read_text("utf-8")).get("ky", [])
    k = {(x["loai"], x["ky"]): x for x in cu}
    hom = datetime.date.today().isoformat()
    for x in ds:  # GIỮ kỳ cũ; kỳ mới ghi ngày phát hiện ở "them" (ô Tin mới)
        cu_x = k.get((x["loai"], x["ky"]))
        if cu_x is None:
            x["them"] = hom
        elif cu_x.get("them"):
            x["them"] = cu_x["them"]
        k[(x["loai"], x["ky"])] = x
    kq = sorted(k.values(), key=lambda x: (x["thi"] or "", x["loai"]))
    if "--thu" in sys.argv:
        for x in kq: print(x)
        return
    cu_s = json.dumps(cu, ensure_ascii=False, sort_keys=True)
    if cu_s == json.dumps(kq, ensure_ascii=False, sort_keys=True):
        print("Không đổi:", len(kq), "kỳ"); return
    OUT.parent.mkdir(exist_ok=True)
    OUT.write_text(json.dumps({"nguon": URL, "cap_nhat": datetime.date.today().isoformat(), "ky": kq},
                              ensure_ascii=False, indent=1) + "\n", "utf-8")
    print("Đã ghi", len(kq), "kỳ →", OUT)

main()
