#!/usr/bin/env python3
"""生成赛博朋克风格的每日存活报告页面 site/index.html"""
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
               .replace("@@HOURS@@", f"{hours:,}") \
               .replace("@@MINUTES@@", f"{minutes:,}") \
               .replace("@@AGE@@", str(age)) \
               .replace("@@TOBDAY@@", str(to_bday)) \
               .replace("@@LIFEPCT@@", f"{life_pct:.2f}") \
               .replace("@@DATE@@", f"{date_str} WEEK-{weekday}") \
               .replace("@@QUOTE@@", quote) \
               .replace("@@SEED@@", today.isoformat())
    print(html)


PAGE = r"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>LIFE-OS // 存活报告</title>
<style>
  :root {
    --cyan: #00f0ff;
    --magenta: #ff2bd6;
    --amber: #ffb800;
    --bg: #04070f;
  }
  * { margin: 0; padding: 0; box-sizing: border-box; }
  body {
    background: var(--bg);
    color: #c8e6ff;
    font-family: "Consolas", "Courier New", "Microsoft YaHei", monospace;
    min-height: 100vh;
    overflow-x: hidden;
    position: relative;
  }
  /* 背景网格 */
  body::before {
    content: "";
    position: fixed; inset: 0;
    background:
      linear-gradient(rgba(0,240,255,.05) 1px, transparent 1px),
      linear-gradient(90deg, rgba(0,240,255,.05) 1px, transparent 1px);
    background-size: 44px 44px;
    mask-image: linear-gradient(to bottom, transparent, black 20%, black 75%, transparent);
    pointer-events: none;
    z-index: 0;
  }
  body::after { /* 扫描线 */
    content: "";
    position: fixed; inset: 0;
    background: repeating-linear-gradient(0deg, rgba(0,0,0,.16) 0 1px, transparent 1px 3px);
    pointer-events: none;
    z-index: 9;
  }
  .wrap { max-width: 860px; margin: 0 auto; padding: 40px 20px 80px; position: relative; z-index: 1; }

  /* 顶部 HUD */
  .hud {
    display: flex; justify-content: space-between; align-items: center;
    font-size: 12px; letter-spacing: 2px; color: #4d7ea8;
    border-bottom: 1px solid rgba(0,240,255,.25);
    padding-bottom: 12px; margin-bottom: 40px;
  }
  .hud .dot { color: #37ff8b; animation: blink 1.2s infinite; }
  @keyframes blink { 50% { opacity: .15; } }

  .sysline { color: #37ff8b; font-size: 13px; margin-bottom: 6px; }
  .sysline::before { content: "> "; color: var(--cyan); }

  /* 主计数器 */
  .counter {
    text-align: center;
    margin: 30px 0 46px;
    position: relative;
  }
  .label { font-size: 14px; letter-spacing: 6px; color: #6db3d9; margin-bottom: 6px; }
  .days {
    font-size: clamp(72px, 18vw, 150px);
    font-weight: 800;
    color: var(--cyan);
    text-shadow: 0 0 8px rgba(0,240,255,.9), 0 0 30px rgba(0,240,255,.55), 0 0 80px rgba(0,240,255,.35);
    line-height: 1.05;
    animation: flicker 4s infinite;
  }
  @keyframes flicker {
    0%, 94%, 98%, 100% { opacity: 1; }
    95% { opacity: .55; }
    97% { opacity: .8; }
  }
  .days .unit { font-size: .32em; color: var(--magenta); text-shadow: 0 0 12px rgba(255,43,214,.8); margin-left: 8px; }
  .subtitle { margin-top: 10px; color: var(--magenta); font-size: 14px; letter-spacing: 3px; }

  /* 数据面板 */
  .grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(160px, 1fr));
    gap: 14px;
    margin-bottom: 30px;
  }
  .card {
    background: linear-gradient(160deg, rgba(0,240,255,.07), rgba(255,43,214,.05));
    border: 1px solid rgba(0,240,255,.3);
    padding: 16px 18px;
    position: relative;
    backdrop-filter: blur(4px);
  }
  .card::before {
    content: "";
    position: absolute; top: -1px; left: -1px;
    width: 14px; height: 14px;
    border-top: 2px solid var(--cyan);
    border-left: 2px solid var(--cyan);
  }
  .card::after {
    content: "";
    position: absolute; bottom: -1px; right: -1px;
    width: 14px; height: 14px;
    border-bottom: 2px solid var(--magenta);
    border-right: 2px solid var(--magenta);
  }
  .card .k { font-size: 11px; letter-spacing: 2px; color: #4d7ea8; margin-bottom: 8px; }
  .card .v { font-size: 26px; font-weight: 700; color: #eaffff; }
  .card .v small { font-size: 12px; color: #6db3d9; font-weight: 400; }
  .card:nth-child(2) .v { color: var(--amber); text-shadow: 0 0 10px rgba(255,184,0,.5); }
  .card:nth-child(3) .v { color: var(--magenta); text-shadow: 0 0 10px rgba(255,43,214,.5); }

  /* 生命进度条 */
  .lifebar { margin-bottom: 34px; }
  .lifebar .row { display: flex; justify-content: space-between; font-size: 12px; color: #4d7ea8; letter-spacing: 2px; margin-bottom: 8px; }
  .track {
    height: 14px;
    border: 1px solid rgba(0,240,255,.35);
    padding: 2px;
    background: rgba(0,0,0,.4);
  }
  .fill {
    height: 100%;
    background: repeating-linear-gradient(45deg, var(--cyan) 0 8px, #0092a8 8px 16px);
    box-shadow: 0 0 12px rgba(0,240,255,.7);
    animation: scan 2.4s linear infinite;
  }
  @keyframes scan { to { background-position: 32px 0; } }

  /* 语录终端窗 */
  .terminal {
    border: 1px solid rgba(55,255,139,.4);
    background: rgba(3,12,8,.8);
    box-shadow: 0 0 24px rgba(55,255,139,.12), inset 0 0 40px rgba(55,255,139,.04);
    padding: 0;
    margin-bottom: 30px;
  }
  .term-head {
    display: flex; gap: 8px; align-items: center;
    padding: 10px 14px;
    border-bottom: 1px solid rgba(55,255,139,.25);
    font-size: 12px; color: #37ff8b; letter-spacing: 2px;
  }
  .term-head i { width: 10px; height: 10px; border-radius: 50%; display: inline-block; }
  .term-head i:nth-child(1) { background: #ff5f57; }
  .term-head i:nth-child(2) { background: #ffb800; }
  .term-head i:nth-child(3) { background: #37ff8b; }
  .term-body { padding: 22px 18px; font-size: 17px; line-height: 1.9; color: #d7ffe9; }
  .term-body .prompt { color: #37ff8b; margin-right: 8px; }
  .cursor { display: inline-block; width: 9px; height: 1.1em; background: #37ff8b; vertical-align: text-bottom; animation: blink 1s steps(1) infinite; }

  .footer { text-align: center; font-size: 11px; color: #2e4a66; letter-spacing: 2px; line-height: 2; }
  .footer a { color: var(--cyan); text-decoration: none; }
</style>
</head>
<body>
<div class="wrap">
  <div class="hud">
    <span><span class="dot">●</span> LIFE-OS v3.7 ONLINE</span>
    <span>@@DATE@@</span>
  </div>

  <div class="sysline">SYS // 读取生命存档… [OK]</div>
  <div class="sysline">SYS // 校验存在性… [CONFIRMED]</div>
  <div class="sysline">SYS // 你还在这里，这就是今天最重要的系统事件。</div>

  <div class="counter">
    <div class="label">你已存活</div>
    <div class="days">@@DAYS@@<span class="unit">天</span></div>
    <div class="subtitle">DAYS ALIVE SINCE 1997.02.24</div>
  </div>

  <div class="grid">
    <div class="card"><div class="k">总小时 HOURS</div><div class="v">@@HOURS@@</div></div>
    <div class="card"><div class="k">总分钟 MINUTES</div><div class="v">@@MINUTES@@</div></div>
    <div class="card"><div class="k">距下次生日 NEXT BIRTHDAY</div><div class="v">@@TOBDAY@@ <small>天</small></div></div>
    <div class="card"><div class="k">当前年龄 AGE</div><div class="v">@@AGE@@ <small>岁</small></div></div>
  </div>

  <div class="lifebar">
    <div class="row"><span>人生进度（按 90 岁估算）</span><span>@@LIFEPCT@@%</span></div>
    <div class="track"><div class="fill" style="width: @@LIFEPCT@@%"></div></div>
  </div>

  <div class="terminal">
    <div class="term-head"><i></i><i></i><i></i><span>DAILY_MOTIVATION.sh — 今日鼓励语</span></div>
    <div class="term-body"><span class="prompt">$</span>echo "@@QUOTE@@"<span class="cursor"></span></div>
  </div>

  <div class="footer">
    SESSION @@SEED@@ // POWERED BY GITHUB ACTIONS<br>
    明天 06:00 自动刷新 · KEEP ALIVE, HUMAN.
  </div>
</div>
</body>
</html>
"""

if __name__ == "__main__":
    main()
