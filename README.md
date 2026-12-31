# Alive Days Bot 🌅

每天早上 6 点（北京时间）自动开一个 Issue，告诉你：

- 你已经存活了多少天（生日：1990-02-24）
- 一句每天不一样的鼓励语

## 原理

- GitHub Actions 定时任务：`0 22 * * *`（UTC 22:00 = 北京时间次日 06:00；Actions 定时可能有几分钟延迟，属正常现象）
- `main.py` 计算存活天数，用当天日期哈希从 100+ 条语录里选一条，每天不同
- 脚本自动去重：同一天重复触发不会重复发
- 收到通知：Watch 本仓库（Settings → Notifications），GitHub 会给你发邮件

## 手动触发

Actions 页面 → Daily Alive Checkin → Run workflow

## 修改生日

编辑 `main.py` 里的 `BIRTHDAY` 一行即可。
