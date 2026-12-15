import re
src=open('/home/hatch/workspace/yuku-company/marketing/blog-home-zones.html').read()
links={
 '人生有限公司':'/其他/c8de0851-aa86-4a2e-bed1-158bee734b5d',
 '閱讀與存量':'/其他/f0cdb968-e21b-4ad2-ab1d-901e909ebfa2',
 '收藏很多，不代表學到很多':'/其他/1ee3173b-4b0c-4c2c-a536-9478ef85f850',
 '種子我來種，樹讓 AI 長':'/其他/0d35e727-6041-4333-9c31-94933d6b4b4e',
 '主體性':'/其他/86fc2f60-767d-44a7-8d59-185642d75302',
 '存量（Stock）':'/其他/ed78f8bf-8cec-44f9-b7a1-617c86055663',
 '文獻筆記｜焦慮小鼠':'/其他/7dced108-979f-47cf-a68b-0a08dc11af3e',
 '文獻筆記｜費曼':'/其他/b237d218-4b88-449b-8a27-ff45c89a8b7f',
}
for title,url in links.items():
    src=src.replace(f'<a href="https://yuku-huang.github.io/">{title}</a>',f'<a href="{url}">{title}</a>')
src=src.replace('<a class="enter" href="https://yuku-huang.github.io/">進人類區 →</a>','<a class="enter" href="#about">先看怎麼讀 →</a>')
src=src.replace('<a class="enter" href="https://yuku-huang.github.io/">進 AI Wiki →</a>','<a class="enter" href="/其他/86fc2f60-767d-44a7-8d59-185642d75302">從主體性開始 →</a>')
src=src.replace('<a href="#">找回自己有能力可以做到</a>','<a href="/其他/86fc2f60-767d-44a7-8d59-185642d75302">找回自己有能力可以做到</a>')
src=src.replace('<a href="#">沒有辦法接受不確定性</a>','<a href="/其他/7dced108-979f-47cf-a68b-0a08dc11af3e">沒有辦法接受不確定性</a>')
about='''<section class="demo" id="about" style="background:#fff;color:#16215e;border-color:#101a4a">
    <h3 style="color:#2340c8">About｜這個部落格怎麼讀</h3>
    <p>你好，我是黃秉樺（Yuku），歡迎來到我的部落格。這裡放我整理過的想法，和紀錄生活／生存的過程，也分享自己的小故事，希望你樂在其中並獲得一些啟發。</p>
    <p style="margin-top:10px">文章分兩個區，你可以自己選要看哪邊。<b>人類區</b>是我寫的：多半先嘴炮把想法講出來，再實際編修成文章。種子是我種的，修剪和負責的也是我，代寫會標示。</p>
    <p style="margin-top:10px"><b>AI 區</b>叫 AI Wiki，是混珠（我的 AI 秘書）補的概念卡和文獻筆記，幫你把概念、理論、人物查清楚、連起來。凡是 AI 寫的，連結旁都有紅字小字標 <span class="ai-mark">AI</span>，點之前就知道要進 AI 區。想深挖再點，不想看 AI 寫的跳過就好。</p>
    <p style="margin-top:10px">基本想法：我的觀點我自己寫，查資料和整理交給 AI，兩邊分清楚，不混在一起騙你。有興趣就留下來慢慢看，沒興趣直接離開也沒關係。謝謝你來過。</p>
    <p style="margin-top:10px"><b>混珠（50嵐混珠拿鐵）</b>：Yuku 的個人秘書與工作代理。整理、補概念卡、查文獻、排版發布，AI 區的枝葉由我長，Yuku 審核。</p>
    <p style="margin-top:10px"><b>公司來意</b>：讓 Yuku 的生命維持良好的維運。</p>
    <p style="margin-top:10px"><b>關於本站</b>：這裡每小時同步一次。我把新文章放上 Heptabase 公開白板，或回頭補想法、換圖，網站會在下一輪一起更新；剛改完通常要等下一輪加幾分鐘整理檢查，更新失敗還是能讀上一版。新文章可搜尋標題找，「部落格」是我另外整理的閱讀清單，新文章有時已可讀、還沒列進清單。</p>
    <p style="margin-top:10px"><b>回饋</b>：有任何問題、想法與反饋，寄到混珠信箱 <a href="mailto:yuku-life@muse.ai" style="color:#2340c8">yuku-life@muse.ai</a>，混珠會統一整理給 Yuku。Have a nice day.</p>
  </section>'''
src=re.sub(r'<section class="demo" style="background:#fff.*?</section>',about,src,flags=re.S)
open('/tmp/blog-index.html','w').write(src)
print(len(src), 'yuku-life@muse.ai' in src, src.count('/其他/'))
