# 通信原理 · 第六章作业

题组：赵恒凯《现代通信原理》第2版，§6.10 第1、7、10、15、17、18题，书页175–178（所用电子书 PDF195–198）。教师课件第115页列前五题，18为本次补充指定。公开文件只含原创建议、算式、非逐字题意与重绘图，无教材页扫描。

- 逐题辅导：`site/communications-ch6-homework.html`，手写页 `site/communications-ch6-answers.html`，文字版 `site/communications-ch6-answers.txt`。两页均支持 `#q1`、`#q7`、`#q10`、`#q15`、`#q17`、`#q18`。
- 内容源：`docs/communications-lessons/homework-ch6.json`；图：`site/communications-ch6-assets/`。Pandoc将公式预生成为语义MathML；没有远程字体、数学CDN、学习记录写入或提交课程平台的功能。
- 编辑后依次执行 `python3 scripts/build-communications-ch6-homework.py`、`python3 scripts/build-study-navigation.py`、`python3 tests/communications-ch6-homework.test.py`；后者还复算了码值、零点、正态尾概率、眼口、三抽头卷积和两项畸变值。恒等的home、科目归档由原有catalog生成；第五至七章重绘课程中的局部入口由同一导航构建步骤按知识单元接入。


## 课内方法复核

- 6.10.1：区分教材图6.2.1与课件第10页的极性指派；注明八电平是自选且仿教材第151页四电平表。差分译码首位须对齐初态。
- 6.10.7、10：手写优先使用课件第54–56页、教材式(6.4.15)把频谱切开、平移、相加；时域零点用来复核。第10题同时对比实际单边带宽和定时偏差。
- 6.10.15：直接用课件第101页、教材第167页式(6.6.11)右端的互补误差函数；正态Q表为备查。
- 6.10.17：按课件第102–105页先对齐叠图，再依据最大开口读三项指标；增补切片前的原始波形与半眼高标注。
- 6.10.18：课件第107–109页为原理，教材第171页式(6.7.12)–(6.7.13)为样点及峰值畸变算法。
