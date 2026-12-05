# -*- coding: utf-8 -*-
import json, math, os, re

def format_time(seconds):
    h = int(seconds) // 3600
    m = int(seconds) % 3600 // 60
    s = int(seconds) % 60
    ms = int(round((seconds - int(seconds)) * 1000))
    if ms >= 1000:
        ms = 999
    return "%02d:%02d:%02d,%03d" % (h, m, s, ms)

def main():
    folder = os.path.dirname(os.path.abspath(__file__))
    out = os.path.join(folder, "srt")
    os.makedirs(out, exist_ok=True)
    n = 0
    for f in os.listdir(folder):
        if not f.lower().endswith(".bcc"):
            continue
        try:
            data = json.loads(open(os.path.join(folder, f), encoding="utf-8").read())
            lines = []
            for i, d in enumerate(data["body"], 1):
                c = re.sub(r"<[^>]+>", "", str(d.get("content", ""))).strip()
                lines.append(str(i))
                lines.append(format_time(float(d["from"])) + " --> " + format_time(float(d["to"])))
                lines.append(c)
                lines.append("")
            open(os.path.join(out, f[:-4] + ".srt"), "w", encoding="utf-8").write("\n".join(lines))
            n += 1
        except Exception as e:
            print("这个文件失败了：", f, e)
    print("完成！共转换", n, "个文件")
    print("结果在这个文件夹：", out)
    input("按回车键关闭窗口")

main()