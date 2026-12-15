# 分區首頁防覆蓋
公開站 index.html/about.html 是分區版（人類區×AI Wiki），不是 Quartz 預設首頁。
伺服器 heptabase-sites-refresh 每小時只產內網 garden，不推 GitHub，不會覆蓋公開站。
若人工重推公開包（/tmp/blog-public）到本 repo，推完必須重跑 build_home.py 產 /tmp/blog-index.html，
再以 Contents API 覆寫 index.html 與 about.html，驗收 https://yuku-huang.github.io/ 含「人類區」「yuku-life@muse.ai」。
