#!/usr/bin/env python3
"""生成「深空存在报告」页面 site/index.html —— 极简、暗色、单一视觉焦点"""
import hashlib
import os
import sys
from datetime import date, datetime, timedelta, timezone

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

BIRTHDAY = date(1997, 2, 24)
TZ = timezone(timedelta(hours=8))

from main import QUOTES  # noqa: E402


def main():
    now = datetime.now(TZ)
    today = now.date()
    days = (today - BIRTHDAY).days
    hours = days * 24
    minutes = hours * 60
    seed = hashlib.sha256(today.isoformat().encode()).hexdigest()
    quote = QUOTES[int(seed, 16) % len(QUOTES)]

    next_bday = date(today.year, BIRTHDAY.month, BIRTHDAY.day)
    if next_bday < today:
        next_bday = date(today.year + 1, BIRTHDAY.month, BIRTHDAY.day)
    to_bday = (next_bday - today).days
    age = today.year - BIRTHDAY.year - ((today.month, today.day) < (BIRTHDAY.month, BIRTHDAY.day))
    life_pct = days / (90 * 365.25) * 100
    date_str = today.strftime("%Y.%m.%d")
    weekday = "一二三四五六日"[today.weekday()]

    html = PAGE.replace("@@DAYS@@", f"{days:,}") \
               .replace("@@DAYSRAW@@", str(days)) \
               .replace("@@HOURS@@", f"{hours:,}") \
               .replace("@@MINUTES@@", f"{minutes:,}") \
               .replace("@@AGE@@", str(age)) \
               .replace("@@TOBDAY@@", str(to_bday)) \
               .replace("@@LIFEPCT@@", f"{life_pct:.2f}") \
               .replace("@@DATE@@", f"{date_str} 星期{weekday}") \
               .replace("@@QUOTE@@", quote)
    print(html)


PAGE = r"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>存在报告 · Presence</title>
<style>
  * { margin: 0; padding: 0; box-sizing: border-box; }

  body {
    background: #060810;
    color: #e8eef7;
    font-family: -apple-system, "PingFang SC", "HarmonyOS Sans SC", "Microsoft YaHei", "Noto Sans SC", sans-serif;
    min-height: 100vh;
    overflow-x: hidden;
    -webkit-font-smoothing: antialiased;
    display: flex;
    align-items: center;
    justify-content: center;
  }

  /* ---- 背景：极光 + 星尘 ---- */
  .aurora { position: fixed; border-radius: 50%; filter: blur(110px); pointer-events: none; z-index: 0; }
  .a1 { width: 56vmax; height: 56vmax; left: -18vmax; top: -22vmax;
        background: radial-gradient(circle, rgba(56,132,255,.16), transparent 62%);
        animation: drift1 34s ease-in-out infinite alternate; }
  .a2 { width: 48vmax; height: 48vmax; right: -16vmax; bottom: -18vmax;
        background: radial-gradient(circle, rgba(168,85,247,.13), transparent 62%);
        animation: drift2 41s ease-in-out infinite alternate; }
  .a3 { width: 30vmax; height: 30vmax; right: 8vmax; top: -10vmax;
        background: radial-gradient(circle, rgba(34,211,238,.10), transparent 60%);
        animation: drift1 47s ease-in-out infinite alternate-reverse; }
  @keyframes drift1 { to { transform: translate(9vmax, 6vmax) scale(1.12); } }
  @keyframes drift2 { to { transform: translate(-7vmax, -8vmax) scale(1.08); } }

  .stars {
    position: fixed; inset: 0; pointer-events: none; z-index: 0; opacity: .7;
    background-image:
      radial-gradient(1px 1px at 18% 32%, rgba(255,255,255,.5), transparent 100%),
      radial-gradient(1px 1px at 67% 18%, rgba(255,255,255,.35), transparent 100%),
      radial-gradient(1.5px 1.5px at 82% 64%, rgba(190,220,255,.45), transparent 100%),
      radial-gradient(1px 1px at 34% 78%, rgba(255,255,255,.30), transparent 100%),
      radial-gradient(1px 1px at 52% 46%, rgba(200,230,255,.40), transparent 100%),
      radial-gradient(1.5px 1.5px at 9% 58%, rgba(255,255,255,.28), transparent 100%),
      radial-gradient(1px 1px at 91% 36%, rgba(255,255,255,.35), transparent 100%),
      radial-gradient(1px 1px at 44% 9%,  rgba(220,240,255,.30), transparent 100%);
    background-size: 640px 640px;
  }

  /* ---- 主体 ---- */
  main {
    position: relative; z-index: 1;
    width: min(680px, 92vw);
    padding: 9vh 0 7vh;
  }

  .meta {
    display: flex; justify-content: space-between; align-items: baseline;
    font-size: 12px; letter-spacing: .28em; color: #5b6880;
    padding-bottom: 18px; margin-bottom: 0;
  }
  .meta b { font-weight: 500; color: #7f8ca3; }
  .rule { height: 1px; background: linear-gradient(90deg, rgba(148,163,199,.35), rgba(148,163,199,.06)); margin-bottom: 11vh; }

  /* ---- 主数字 ---- */
  .eyebrow {
    text-align: center;
    font-size: 13px; letter-spacing: .55em; text-indent: .55em;
    color: #8b97ad;
    margin-bottom: 2.4vh;
  }
  .hero { text-align: center; position: relative; }
  .halo {
    position: absolute; left: 50%; top: 54%; transform: translate(-50%, -50%);
    width: 78%; height: 120%;
    background: radial-gradient(ellipse, rgba(99,140,255,.14), transparent 66%);
    filter: blur(34px); pointer-events: none;
  }
  .days {
    position: relative;
    font-size: clamp(84px, 21vw, 172px);
    font-weight: 200;
    line-height: 1;
    letter-spacing: .01em;
    font-variant-numeric: tabular-nums;
    background: linear-gradient(165deg, #dbeafe 4%, #7cc4fb 34%, #8f7df6 68%, #d896f2 96%);
    -webkit-background-clip: text; background-clip: text;
    -webkit-text-fill-color: transparent; color: transparent;
    filter: drop-shadow(0 6px 34px rgba(110,140,255,.30));
  }
  .unit {
    font-size: clamp(20px, 4.4vw, 30px);
    font-weight: 300; color: #94a0b8;
    margin-left: .35em; letter-spacing: .3em;
  }
  .since {
    margin-top: 2.6vh;
    text-align: center;
    font-size: 12px; letter-spacing: .4em; text-indent: .4em;
    color: #5b6880;
  }

  /* ---- 人生进度 ---- */
  .life { margin: 9vh 0 0; }
  .life .row {
    display: flex; justify-content: space-between;
    font-size: 11px; letter-spacing: .3em; color: #6b7891;
    margin-bottom: 12px;
  }
  .life .row b { font-weight: 500; color: #9fb4d8; font-variant-numeric: tabular-nums; letter-spacing: .12em; }
  .track { position: relative; height: 2px; background: rgba(148,163,199,.16); }
  .fill {
    position: absolute; left: 0; top: 0; height: 100%;
    background: linear-gradient(90deg, rgba(124,196,251,.25), #7cc4fb, #8f7df6);
    box-shadow: 0 0 12px rgba(124,196,251,.55);
    width: 0;
    animation: grow 1.6s cubic-bezier(.25,.7,.2,1) .7s forwards;
  }
  .fill::after {
    content: ""; position: absolute; right: -4px; top: 50%;
    width: 8px; height: 8px; transform: translateY(-50%) rotate(45deg);
    background: #cfe3ff;
    box-shadow: 0 0 14px 3px rgba(143,125,246,.85);
  }
  @keyframes grow { to { width: var(--w); } }

  /* ---- 数据行 ---- */
  .stats {
    display: flex; justify-content: space-between;
    margin-top: 7vh;
    text-align: center;
  }
  .stat { flex: 1; padding: 0 8px; }
  .stat + .stat { border-left: 1px solid rgba(148,163,199,.14); }
  .stat .k { font-size: 11px; letter-spacing: .32em; text-indent: .32em; color: #6b7891; margin-bottom: 10px; }
  .stat .v {
    font-size: clamp(19px, 4vw, 26px); font-weight: 300;
    color: #dce6f5; font-variant-numeric: tabular-nums;
  }
  .stat .v small { font-size: 12px; color: #7f8ca3; font-weight: 400; margin-left: 2px; }

  /* ---- 语录 ---- */
  .quote-block { margin-top: 10vh; text-align: center; }
  .quote-block .qmark { font-size: 34px; color: #4d5a74; font-family: Georgia, serif; line-height: 1; }
  .quote {
    margin: 10px auto 0; max-width: 30em;
    font-size: clamp(16px, 3.4vw, 19px);
    font-weight: 300; line-height: 2.15;
    color: #dbe4f0;
  }

  /* ---- 页脚 ---- */
  .foot {
    margin-top: 9vh; text-align: center;
    font-size: 11px; letter-spacing: .3em; color: #454f63;
  }

  /* ---- 入场动画 ---- */
  .reveal { opacity: 0; transform: translateY(16px); animation: rise 1s cubic-bezier(.2,.65,.25,1) forwards; }
  .d1 { animation-delay: .1s } .d2 { animation-delay: .28s } .d3 { animation-delay: .46s }
  .d4 { animation-delay: .64s } .d5 { animation-delay: .82s } .d6 { animation-delay: 1s }
  @keyframes rise { to { opacity: 1; transform: none; } }

  @media (prefers-reduced-motion: reduce) {
    .reveal { animation: none; opacity: 1; transform: none; }
    .fill { animation: none; width: var(--w); }
    .aurora { animation: none; }
  }
</style>
</head>
<body>
<div class="aurora a1"></div>
<div class="aurora a2"></div>
<div class="aurora a3"></div>
<div class="stars"></div>

<main>
  <header class="reveal d1">
    <div class="meta"><b>存在报告 · PRESENCE</b><span>@@DATE@@</span></div>
    <div class="rule"></div>
  </header>

  <section class="reveal d2">
    <div class="eyebrow">你 已 存 活</div>
    <div class="hero">
      <div class="halo"></div>
      <span class="days" data-target="@@DAYSRAW@@">@@DAYS@@</span><span class="unit">天</span>
    </div>
    <div class="since">自 一九九七年二月二十四日 起</div>
  </section>

  <section class="life reveal d3">
    <div class="row"><span>人生进度 · 按九十岁计</span><b>@@LIFEPCT@@%</b></div>
    <div class="track"><div class="fill" style="--w: @@LIFEPCT@@%"></div></div>
  </section>

  <section class="stats reveal d4">
    <div class="stat"><div class="k">小 时</div><div class="v">@@HOURS@@</div></div>
    <div class="stat"><div class="k">分 钟</div><div class="v">@@MINUTES@@</div></div>
    <div class="stat"><div class="k">距生日</div><div class="v">@@TOBDAY@@<small>天</small></div></div>
    <div class="stat"><div class="k">年 岁</div><div class="v">@@AGE@@<small>岁</small></div></div>
  </section>

  <section class="quote-block reveal d5">
    <div class="qmark">“</div>
    <p class="quote">@@QUOTE@@</p>
  </section>

  <footer class="foot reveal d6">每天 06:00 · 由 GitHub Actions 生成</footer>
</main>

<script>
  // 主数字滚动：从 0 数到目标，1.8s 缓出
  (function () {
    var el = document.querySelector(".days");
    if (!el || !window.matchMedia("(prefers-reduced-motion: no-preference)").matches) return;
    var target = parseInt(el.dataset.target, 10);
    var t0 = null, DUR = 1800;
    function fmt(n) { return n.toLocaleString("en-US"); }
    function tick(ts) {
      if (!t0) t0 = ts;
      var p = Math.min((ts - t0) / DUR, 1);
      var eased = 1 - Math.pow(1 - p, 3);
      el.textContent = fmt(Math.round(target * eased));
      if (p < 1) requestAnimationFrame(tick);
    }
    el.textContent = fmt(0);
    requestAnimationFrame(tick);
  })();
</script>
</body>
</html>
"""

if __name__ == "__main__":
    main()
