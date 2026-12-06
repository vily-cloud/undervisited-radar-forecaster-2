import json, math, os
fn = os.listdir("/input/")[0]; gs = list(json.load(open("/input/" + fn)).values())[1]
mkt, scored = [], []
for g in gs:
    gid, *r, tot, fav, ses, age, day = g.values()
    if age > 90: mkt.append(50 * day[-1] / (day[0] + 1))
    if tot >= 25000: continue
    nr = sum(day[-3:]) + 45
    r7 = max(-3, min(50 * math.log(nr / (sum(day[-10:][:3]) + 45)) / 7, 14))
    r14 = max(-3, min(50 * math.log(nr / (sum(day[-age:][:3]) + 45)) / max(1, min(age, 14) - 3), 14))
    cap = tot * (age < 6) + 3 * sorted(day[-10:-3])[3] + 100; bs = (day[-1], min(sorted(day[-3:])[1], cap))[age >= 3]
    nz = [v for v in day if v]; st = [100 * math.log((nz[i] + 15) / (nz[i + 1] + 15)) ** 2 - 10 for i in range(len(nz) - 1)]
    vol = sum(st) / len(st) if len(st) > 4 else 0
    pts = (50 * r7 / (1 + 3 / min(age, 7)) - 196 * r14 / (1 + 4 / min(age, 14)) + (255 * (age < 5) - 705) * math.log((bs + 20) / (100000 - tot)) + (365 * (age < 5) + 35 * max(0, r14) / (1 + 4 / min(age, 14)) + 100) * math.log((tot + 100) / (fav + 3) / ses) + 635 * math.log((sum(day[-7:]) + 70) / (day[-1] + 10)) + 320 * (age < 15) + 620 * (age == 2) + 1245 * (age < 5) + 35 * max(0, vol))
    scored.append((pts, gid))
md = sorted(mkt or [50])[len(mkt) // 2]; tk = 2 * (md >= 41) + 4 * (md >= 47) + 4 * (md >= 57)
json.dump([gid for pts, gid in sorted(scored)[:tk]], open("/output/" + fn[:-2] + "out", "w"))
