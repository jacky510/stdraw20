# stdraw20 · 43 图 plain-auto 漂移登记册（A 档双腿机制，stdraw20 版）

> 开册：2026-12-19（承接会话）。机制来源：Hermes `docs/a-tier-drift-registry.md`
> （移交包 `docs-hermes/`），按 stdraw20 实况改写。

## 0. 用途与边界

- 本册登记 **plain-auto 管线**（默认 `--recipe auto`，无旗标）在 43 图语料
  （`_handover-from-hermes/fixtures/sweep-43figs/new/`，Hermes 考卷）上的
  逐字节漂移。工具 = `w0/tools/sweep43_doublerun.py`（双腿同树字节一致 =
  确定性证明；`--baseline` 逐图比对 = 漂移面 + 质量非回归）。
- **管线口径纪律（12-19 归因卡判例）**：auto 输出永不与 replay 记录比 grade。
  本册只管 plain-auto；手排保真基准（corpus-100，`redeliver_corpus_100.py`
  回放 `positions-*.json`）是另一道验收题，其记录存 `w0/dbg4/corpus-100/`
  与 `closure-truth-2026-12-09.json`，不在本册比对面内。
- 登记 = 承认字节变了 + 用逐图质量对比证明没有变差；**不存在「刷基线」**
  这个动作。每条登记写明：批准来源 / 变更内容 / 两腿口径 / 汇总数字 /
  漂移归因 / 逐图表。一条登记对应一次合入 table-veto 的默认行为变更。
- manifest 存**原始特征**（grade/gates/交叉三口径/placement/n/m/min_clear/
  六件套 sha256/引擎 HEAD/秒表），不存定价分——换权重可离线重算。

## 登记 #0 · 继承基线（2026-12-19，sweep43 首跑，双腿字节一致）

- **确定性**：43 图 × 2 腿六件套 sha256 **全部一致**（DETERMINISM OK）；
  每腿墙钟 14.1 分钟（同机）。
- 引擎 HEAD：45aeb25（卡 A λ tie-break 收官提交）。产物位：
  `w0/dbg4/takeover-1219/sweep43-baseline/`（manifest-leg1/2.json +
  leg1|leg2/<fig>/ 六件套）。仓内考卷源 = `tests/fixtures/sweep43/`。
- **覆盖 42/43**：`tragedycloud-10` 的考卷 DSL 含 `@anchors src=…,dst=…`
  行内锚指派（Hermes 线方言；stdraw20 语法 = 仅 `@loops` 尾注，
  `dsl.py:32`），解析拒绝、无证书——**票**：从 Hermes main（`stdraw-archived`
  仓）移植该语法或按 stdraw20 方言重导该板；移植前本册按 42 图口径运行。
- **grade 面（plain-auto 基线，诚实记录）**：
  - classic 22 可解析板：**19 best**（全部 n≤6 模板族：ring-cycle ×8 /
    column-chain ×7 / bowtie-vertex ×3 / symmetric ×2 / spine-wing ×1，
    全部 c0/v0/press0）；**3 uncertified** = 恰为三张 n=10 板
    （bullwhip-10 / growth-burden-10 / success-to-the-successful，
    layered 或 ring 兜底，各 c1/v1）。
  - random-n10 ×20：**全 uncertified**（基线既知状态；i04/i12/i16 另有
    rc=1 = 几何报告 fail>0 约定口径，证书照常落盘）。
  - **结构性规律**：n≤6 模板板全 best；n=10 板无一 best——引擎自排的
    n=10 质量缺口与本册起点基线一并诚实入账（v2.1 S1 质量档的改进空间）。
- 本册后续用途：任何 table-veto 默认行为变更 = 43 图重跑（`--baseline`
  本基线）→ 漂移表 → 登记。CI 快相位 = `checks-determinism`（10 小图
  抽样双跑字节门，已入 `.github/workflows/ci.yml`）。

## 附 · 12-19 plain-auto 四板参考件

经典 w2 语料四板的 plain-auto 参考件（`w0/dbg4/replan-1215/`）：
`lambdacheck-real-*` = λ 版腿、`lambdabase-real-*` = pre-cardA 基线腿，
两腿六件套 sha256 全同（卡 A 零字节影响）。参考值：
credit uncertified c2/v4 · climate uncertified c3/v3 · beer certified_b ·
antibiotic best。后续 plain-auto 演化以此链比对。

## 登记 #1 · v2.1 S1 四层目标骨架落 column 家族（2026-12-19，a3788c2）

- **批准来源**：TAKEOVER-PLAN-1219 第 3 步（owner 12-19 分档令：第一期产出
  poplog 第一题成绩交判读）；v2.1 终稿增补 §A/§B2/§D/§F。
- **变更内容**：①column 家族四层选优（F/Q1 三态/Q2 O_form/T 平票），轴柱
  变体（`place_column_axis`：单轴 uniform pitch + 互惠对 16 锚位轨/镜像弧，
  `set16` 旗标锚位口径）与 classic 候选在真实 Router trial 证据上竞争；
  触发纪律 = 无互惠对不生成候选。②证书增量层（crossings 三态 / structure
  applicability + s2_mirror / routing R_cost 逐边分量 / selection 台账）+
  form.status（与 form 门单一来源）；hygiene_grade 值域一字未动。③判读页
  形态横幅（`formfacts.py`，从交付几何重算，不读证书字段）。④新纯库模块
  symmetry.py / fourlayer.py / formfacts.py。`STDRAW_V21_FOURLAYER=0` 可关。
- **两腿口径**：43 图 × 2 腿，引擎 HEAD = a3788c2，**六件套 sha256 双腿全同
  （DETERMINISM OK）**。产物 = `w0/dbg4/v21-s1/sweep43-posta3788c2/`
  （manifest-leg1/2 + drift-vs-baseline.json）。基线 = 登记 #0。
- **汇总数字（质量非回归全过）**：grade 19 best → 19 best、23 uncertified →
  23 uncertified（逐图无一降级）；交叉三口径逐图 **0 上升**（n10 板
  1→1/2→2… 全同）；**几何变化仅 population-logistic 一张**
  （geometry_report 仅它漂移 = 轴柱交付，见下），其余 41 张几何字节不变。
- **漂移归因（42 图漂移全表归类）**：
  - 全部 42 图 certificate.json：+v21 层 +form.status（增量键，§D 六层
    证书 S1 子集）。
  - 全部 42 图 demo-2d.html：+Form facts 横幅（几何重算，owner 红线 #1
    载体）。
  - 6 张 column 图（bullwhip / burnout-attrition / limits-to-growth /
    renewable-resource / tragedy-of-the-commons / urban-migration）
    layout.json：mode_decision_trace 增 `v2.1 four-layer (column family)`
    条目（触发=false，原因=无互惠对）——**纯 trace 元数据，几何不变**。
  - population-logistic：**唯一几何漂移**。classic 侧柱（deaths 离轴、
    互惠对不镜像、CV 0.242）→ 轴柱（4/4 卡单轴 x=144、pitch CV 0.000、
    互惠对 2/2 镜像 rail+mirror-arc dev 双 0.0、**S2=1.0**）；四层台账
    C*=0 proven_lower_bound（图平面），O_form 82.3 vs 1116.4；kind 对照
    [poly,arc,arc,arc,line,line] → [arc,arc,line,line,line,line]；
    grade best 保持、0 交叉 0 压框、14 checks 全过。
- **逐图表**：见 drift-vs-baseline.json（42 条，全部 grade/cross 同值）。
  成绩包 = `w0/dbg4/v21-s1/poplog-scorecard.html`（UT5 判据表 + 三方渲染
  链接：真值 / classic 基线 / S1 交付），poplog 六件套 =
  `w0/dbg4/v21-s1/poplog-axis/`。
- **诚实登记**：①轴柱镜像弧凸度取最小可行（23px vs 真值 ~60px，无美学
  权重——owner 判读后若偏好更圆润弧可单列调参卡）；②R_cost crowd 口径
  = 8px 内异边样本邻接数（计数），绕行/贴近成对偏好数据齐后按 §A3 追加；
  ③四层选择证据 = trial 期真实 Router 输出（候选间公平），证书仍以交付
  几何单真值复算（两点已分离记录）。

## 登记 #2 · v2.1 S1 二期：质量档候选阶梯上 n=10 墙（2026-12-20，374d3d2）

- **批准来源**：owner 12-19 判读（接受 poplog + 警示「图很简单」）后的授权
  夜班（「全权处理后面的工作」）；TAKEOVER-PLAN 第 3→4 步过渡，
  v2.1 §C1/C2 候选生成 + 质量档（n≤10 必达手排水平）定向。
- **变更内容**：①layered 质量档（n≤10）逃生梯触发 pairs>2→**pairs>0**
  （旧触发 = 11-20 窗 certified_b band-1 语义，质量档 best-or-nothing）；
  ②候选比较升级四层序（F 破门旗 → Q1 pairs → 计数 → Q2 O_form 桶），
  全平保 incumbent 字节不变；③两新候选——sugiyama.py barycenter 全局
  重排（§C2 阶段 2）+ feedback.py 最小反馈边集（§C1：n≤14 位掩码子集
  DP 精确 + ELS 贪心；反转仅布层脚手架，DSL 方向/箭头不动；
  _layered_placement 加 break_edges）；④dense 部分吸附重试
  （Router.anchor_snap 加 skip_edges——1 个端点放不下不再陪葬全体）。
  选优台账进 mode trace + 证书 v21.selection。无旗标开关（行为=登记）。
- **两腿口径**：43 图 × 2 腿，HEAD 374d3d2，**六件套 sha256 双腿全同
  （DETERMINISM OK）**。产物 = `w0/dbg4/v21-s1/sweep43-post374d3d2/`。
  基线 = 登记 #0。全量 pytest 401 过/1 跳（scalability n20 墙钟预算件
  单独跑通过：253s/腿 < 300s 预算；套件内边缘抖动=既有）。
- **汇总数字**：**grade 19 best → 20 best / 23 uncertified → 22**（唯一
  翻转 = **bullwhip-10 uncertified c1/v1 → BEST**——语料首张 n=10 best；
  触发校准让阶梯在 1 交叉就跑 + reorderB 找到 0 交叉 + O_form 桶在同
  0 交叉下选 1798 < feedbackD 1944）；**交叉/grade 零降级**。
- **n=10 面板逐图（视觉交叉与锚位违规，baseline→post）**：
  - bullwhip-10: vis 1→0 / viol 2→0 / **grade→best**
  - random-n10-i05: vis 4→**2**（barycenterC 首胜）/ viol 0→4（见诚实项②）
  - random-n10-i00: vis 2→2 / viol **32→2**（部分吸附）
  - growth-burden-10: vis 1→1 / viol **34→6**（部分吸附）
  - i12/i04/i16/i01 等：vis 持平、viols 持平或收窄；零回归。
- **漂移归因（42 图全表，drift-vs-baseline.json）**：全部 42 图
  certificate/demo（v21 层 + 横幅，同登记 #1 口径）；触发板上
  layout.json（候选采纳）；**几何漂移集中 14 张 layered 板**（阶梯
  作用域），19 张 best 经典板全部字节级 grade 保持。
- **诚实登记**：①i05 的 anchors 0→4——阶梯比较的是吸附前路由证据，
  锚位归属由后段 snap/deferral 决定，二者口径未打通（候选级吸附结果
  未计入比较）；登记为已知口径缺口，修法=候选级 snap 试算入 F 层，
  排下一卡。②feedbackD 在语料上未胜出（环板仅 2 张且 reorderB 已
  到 0/1 交叉）——机制保留（最小性对拍过），语料覆盖待更多环板。
  ③i00 剩 2 交叉、i05 剩 2 交叉（手排=0）——行指派候选空间
  （x-位置 barycenter、层指派变体）= 下一前沿，解在 rows 家族
  未搜的连续布点空间（差距表 `w0/dbg4/v21-s1/n10-gap-table.md`）。
- **流程教训（登记在案）**：43 图跑批与改码并行 = subprocess 按图启动
  加载当前树 → 混码（本卡 post2 跑批作废重跑；跑批窗口禁改码）。

## 登记 #3 · barycenterX 候选实验与回退（2026-12-20 晨，0db6dda→489f174）

- **实验**：位置 barycenter 候选（邻行 X 均值口径，可撼动索引口径的不动点
  incumbent；提交 0db6dda）。
- **双跑实测（HEAD 0db6dda，DETERMINISM OK）**：grade 面 20 best / 22
  uncertified 持平（bullwhip-10 best 保持）；**random-n10-i01 回归：
  视觉交叉 2→3**——阶梯以 trial 路由证据（barycenterX 1 pair 最优）选中
  它，交付画布（吸附+修复链后）却是 3 vis，劣于 incumbent 的交付 2。
- **裁定：回退（489f174）**。净效应为负（一板回归、零板获益），且暴露
  登记 #2 诚实项②的完整形态：**trial 证据（joint_reroute 后路由对）与
  交付口径（修复链+吸附后几何复数）跨候选不可单调映射**——i01 上
  incumbent trial 3 pair 交付 2 vis，barycenterX trial 1 pair 交付 3 vis。
  候选生成本身无罪（位置 barycenter 确实生成了索引口径到不了的行序），
  **比较器证据模型不足**。
- **修复方向（下一卡）**：候选级「交付口径试算」——每候选跑修复链+
  吸附后按交付口径复数（vis/anchors），以其为 Q1 证据；成本=每候选一次
  修复链（质量档 n≤10 可承受，需预算入阶梯）。修成前位置 barycenter
  不入阶梯（本登记即防复发记录）。
- **保留资产**：sugiyama.barycenter_rows 的 positions 参数（纯函数、
  已测，随回退移除；修复卡重引）。UT 台账断言去脆化（基础三候选存在性
  断言替代精确计数——保留于树）。
- 流程注：0db6dda 未推送即回退（夜班窗口内自纠）；回退后树与 26c4467
  字节级同（git diff 验证空）。

## 登记 #4 · owner 分档令修订：n≤20 质量档 / 21-30 尽力 / >30 不做（2026-12-20，3d0ce3b）

- **批准来源**：owner 12-20 晨指令（stdraw20 与 stdraw/Hermes 节点范围脱钩；
  取代 v2.1 §G 旧档）。全量 pytest 402 过/1 跳。
- **变更内容**：`GRADED_N_MAX 20→30`（21-30 尽力档开 certified_b 披露层；
  n>30 无 B 级契约）+ 质量档行为（layered 逃生梯 pairs>0 触发）扩到 n≤20。
  JOINT_THRESHOLD=10 不动；11-20 保留 certified_b 近失披露层（解读已向
  owner 报备：若要求 11-20 只认 best 则另改）。结构族上限（column 12/
  模式链 12）与 SPREAD 门不盲扩——考卷支撑的校准卡，工作项登记。
- **两腿口径**：43 图 × 2 腿，HEAD 3d0ce3b，**六件套 sha256 双腿全同
  （DETERMINISM OK）**。产物 = `w0/dbg4/v21-s1/sweep43-post3d0ce3b/`。
- **汇总**：grade 面 20 best / 22 uncertified / 1 None（与登记 #2 后持平；
  vs 基线唯一翻转仍为 bullwhip-10→best）。**几何零漂移**（layout.json/
  geometry_report 与 374d3d2 轮逐字节同）。
- **漂移归因**：9 张 uncertified n≤10 板 certificate/demo 字节变 = 仅
  grade_note 文本（「outside the graded window (10 < n <= 20)」→
  「(10 < n <= 30)」——窗口常量进备注字符串，变更后备注如实反映新窗口；
  其余 33 板字节全同）。
- **语料升格登记**：credit/climate（n=18）自本登记起属质量档（n≤20），
  其 plain-auto uncertified/4 交叉 vs 手排 best/0 交叉 = 质量档正式缺口
  （差距表 `w0/dbg4/v21-s1/n10-gap-table.md` 已升格标注）。21-30 档
  零考卷——fixture 工作项（owner 手排或生成考卷，依 owner 排期）。

## 登记 #5 · 候选级交付口径试算：比较器证据模型修复 + 位置 barycenter 重引入（2026-12-20 午后，21ce0c0）

- **批准来源**：登记 #3「修复方向（下一卡）」+ 登记 #2 诚实项①（候选级
  snap 试算入 F 层）；owner 12-20 指令「继续 stdraw20 的工作」。全量
  pytest 403 过/1 跳（scalability 墙钟预算件单独跑口径不变）。
- **变更内容**：①阶梯比较器升级**候选级交付口径探针**（每候选以自身
  试算路由为 hint 重放交付全序：`_plan_routes`（er machinery + legacy
  probe）→ 修复链（含 anchor_snap 探针/部分吸附重试）→ hotspot reroute
  → table veto → 组装 → 证书在交付画布上复数）；②证据模型：F 层 =
  交付口径 press/clearance/平滑/**anchors_standard**（登记 #2 诚实项①
  落地；owner 11-14 裁定「anchors_standard 是硬门，交叉数不可补偿」的
  一般化），Q1 = 交付 vis（含 fan，登记册 vis 口径），Q2 保持试算
  O_form 桶，T 不变；全平按 index 保 incumbent 字节不变；探针机器故障
  回退试算证据并 probe_ok=false 落台账；③位置 barycenter（barycenterX）
  随 0db6dda 资产原样重引入（sugiyama.barycenter_rows positions 口径 +
  阶梯接线 + UT 去脆化）——其 i01 倒置（试算 1 pair 最优 → 交付 3 vis
  + ast 2 破门）被探针精确拦截，登记 #3 的回归不可复发。无旗标开关
  （行为=登记）。
- **两腿口径**：43 图 × 2 腿，HEAD 21ce0c0，**六件套 sha256 双腿全同
  （DETERMINISM OK）**。产物 =
  `w0/dbg4/v21-s1/sweep43-post21ce0c0/`。基线 = 登记 #0。
- **汇总**：grade 面 best **19→20**（基线 19 best → 20 best；唯一翻转
  仍为 bullwhip-10 uncertified→BEST，登记 #2 的胜利保持；无新增 best、
  无 best 丢失）。tragedycloud-10 grade=None rc=1 为既有（374d3d2/
  3d0ce3b 两轮日志同）。**anchors_standard 硬门在 7 张板修通、0 张破**：
  bullwhip-10（→BEST）+ growth-burden-10/i00/i06/i07/i12/i16（dense
  deferral 全有全无病灶 32-34 端点离集 → 0/2 违规，登记 #2 时代未修的
  正式缺口家族整体收敛）；i11 另修通 lines_no_coincidence。
  **交叉 UP 3 张（F 层 ast 优先的裁定换面，两面账如实列）**：
  - i00：cross 2→3（vis 2→4、fan +1）、ast 32→0、**coincidence 0→1
    （新破门）**
  - i06：cross 1→2（vis 2→3）、ast 32→0、coincidence 1→1（两侧均破，
    持平）
  - i19：cross 1→2（vis 2→2、fan 1→0）、ast 32→**2**（门仍破但近清）
  其余几何漂移板 cross/vis 持平（i16 vis 3→4 fan+1 但 cross 3→3；
  growth-burden-10 vis 1→3 fan+2 但 coincide 2→1 改善、ast 34→0）。
- **诚实登记**：①**i05 裁定翻转**：登记 #2 的 barycenterC 首胜
  （vis 4→2）被真比较器撤销——该胜利以 4 个交付不出的锚位换得（探针
  实测 barycenterC 交付 ast 4/vis 2 vs reorderB ast 0/vis 4，F 层裁定
  reorderB）；i05 回到基线交叉水平、锚位保持 0；vis 收益留给行指派
  前沿卡（须 vis 与 anchors 两样都拿，手排真值两者皆 0 证明可达）。
  ②**探针位置污染（本卡修复）**：`_assemble_v4` 的 viewBox 平移原地
  回写 pos/y（t5-low-density-revert 板实测 +48/+168/+264px），探针按
  引用传入=采纳前污染候选几何、交付画布随探针开关漂移（ast 0↔3，
  pytest 首个失败即此）——修法=探针入口 pos/y 值克隆 + hint 路由深
  克隆；**portfolio 终选器 `_delivered_defects` 存在同款隐患**（frozen
  语料 dx=0 未触发，潜在，未动，工作项）。③**既有发现（非本卡引入，
  工作项登记勿顺手修）**：a) column-unify 在分层 core≤10 路径是死路径
  （pos 值 int 传 `_column_clusters` TypeError 被 unify try/except 静默
  吞掉；i01 mode trace 无 column-unify 规则实测；12-19 卡的 bug——
  owner 两次点名的「排列不整齐」实际从未生效）；b) ladder 时代
  `_win==0` 交付 hint（=_routes0）画布与前 ladder 基线 fresh-route_all
  画布存在缓存态分歧（i01 incumbent 探针 vis 6 vs 基线交付 vis 2 的
  来源；hint 机制既有行为）。④**成本**：探针 ~12-15s/候选 × 4-5 候选
  （i05 143s / i01 176s vs HEAD 99/100s）——登记 #3 要求的「预算入
  阶梯」实测口径；43 图双跑全程 ~70 分钟（leg1 30 分 / leg2 40 分，
  14:22–15:32）。⑤探针不覆盖 ladder 之后的
  column-unify 段（与 portfolio 终选器同口径的既定边界；且该段当前
  为死路径，见③a）。⑥**开放点（待 owner 表态）**：lines_no_coincidence
  也是组装期硬门——i00 新画布 coincidence 0→1 提示 F 层是否纳入
  coincidence 旗标（与 ast 的优先序未裁定，本卡保持 ast-only，登记
  不裁）。
- **漂移归因（42 图全表）**：14 张分层阶梯板 geometry/certificate
  变（探针裁定换面，见上两面账）+ 全语料 certificate/demo 的
  v21.selection/ledger 结构变化（登记 #1/#2 口径的 v21 层增字段）；
  19 张 best 经典板全部字节级 grade 保持。

## 登记 #6 · 分档令 v2：毕业式档位目标（2026-12-20 16:50，9ba8b06）

- **批准来源**：owner 12-20 15:42 指令——n≤10 必达人类水平；11~20 达人类
  水平 80%；21~30 达 60%；30 以上不做。取代登记 #4 的二值分档表述
  （该档 11-20 解读待复核项就此关闭：不要求 11-20 只认 best）。
- **变更内容**（纯评级阶梯，零引擎行为变更）：①floor 拆两层——卫生
  floor（压框/净距/16 锚位/无重合）+ 带 1 上限（vis ≤2）；②**certified_c
  档复活**（11-24 裁决注释预留位）：20<n≤30 + 卫生 floor 清 + 交叉超带
  如实披露 = 60% 档目标；③11-20 卫生清但交叉超带 → uncertified + 「80%
  档目标 certified_b 未达」诚实备注（旧文案经 floor_ok 埋入的上限误标
  为「floor broken」——对卫生实际清的板是误报，本卡修正）；④n≤10 全部
  路径 grade 值与合格备注串逐字保留。分档 UT 4 新增判别探针（可达/
  卫生拒/下闭 21/上闭 30），分档面 17/17。
- **两腿口径**：43 图 × 2 腿，HEAD 9ba8b06，**六件套 sha256 双腿全同
  （DETERMINISM OK）**。产物 =
  `w0/dbg4/v21-s1/sweep43-post9ba8b06/`。基线 = 上一登记态
  sweep43-post21ce0c0/leg1（隔离本卡漂移；对登记 #0 的累计面见 #5）。
- **汇总**：**几何零漂移**（layout.json/geometry_report 与 21ce0c0 轮
  逐字节同）；grade 面不变（20 best）。漂移仅 4 板（i04/i05/i12/i16）
  certificate/demo 的 grade_note 文本：卫生清·超带板从误标的「floor
  broken (crossing band 2)」修正为「floor clean, outside the graded
  window, not best」——备注文本级漂移，grade 不变，其余 39 板字节全同。
- **诚实登记**：①**11-20 档验收现状（w2 语料，HEAD 实测）**：
  climate-policy（n=18）卫生 floor 已全清，vis 3——**距 certified_b
  （80% 档）仅 1 个视觉交叉**；credit-cycle（n=15）ast=2 + vis 4
  （fan 2）——需 ast 修复 + 削 2 交叉。②**成本实锤**：climate 832s/板、
  credit 321s/板（>10 机制 polish+anneal 就位后）——11-20 阶梯扩展的
  全候选×交付探针不可承受，**并入行指派候选族卡**（决赛圈-only 探针 +
  候选封顶的预算守卫），本卡不扩触发。③**差距表修正**：credit 当前
  fixture 实为 n=15 m=25（表载 n=18 m=29 为陈旧参照）。④scalability
  n20 预算件按 #2 以来协议单跑 PASS（套件内边缘抖动=既有；本轮套件内
  触发，单跑 1249s 总时长为机器负载所致，预算断言口径无损）。⑤main
  线 CI 红灯（32c2527 承接推送的 2 个 Hermes 线测试，合并信息已申报
  2f-baseline-preexisting）经 PR #3 以 xfail+诊断清绿——诊断=CI-only
  （Linux 字体环境致 anchor_snap deferral 结果不同，Windows xpass），
  cherry-pick 整合期根治；属 main 线维护，不涉本册口径。
- **下卡**：行指派候选族（n≤10 必达档主杠杆 + 11-20 的 certified_b
  缺口同卡收口）；解图困难时按 owner 12-20 授权启动人机交互
  （demo-2d.html → 导出 → --from-layout 收编）。

## 登记 #7 · 行指派候选族 + owner 手法揭示与卡转向（2026-12-20 夜，685f1e4）

- **批准来源**：owner 15:38「按你推荐继续推进」（行指派族）+ 21:04 方法揭示
  （「平面嵌入手法 + 扩大三角形内部空间…交叉消失后尽量做平行垂直排布」）
  + 22:14 夜班全权授权。全量 pytest 405 过/1 跳（scalability 按协议单跑
  PASS）。
- **变更内容**：①alapE——ALAP 重分层（汇侧 longest-path 镜像，拓扑向下
  有效的合法分层，行成员与源侧族实质不同）；②rowmoveF——代理引导行移动
  爬山（单节点相邻行移动，免费行分区交叉势代理，严格改进步 ≤3 轮）。两者
  经交付口径探针诚实竞争。无旗标开关（行为=登记）。
- **两腿口径**：43 图 × 2 腿，HEAD 685f1e4，**六件套 sha256 双腿全同
  （DETERMINISM OK）**。产物 = `w0/dbg4/v21-s1/sweep43-post685f1e4/`。
  基线 = sweep43-post9ba8b06/leg1（隔离本卡；含 0.12.0 版本收口的机械
  版本串漂移，见 #6 注记——42 板 certificate/layout 的 tool.version 字段）。
- **汇总（两面账）**：grade 面不变（20 best）。**i04：cross 4→3，alapE
  （ast 0/vis 3）严格改善**；**i09：cross 1→3，rowmoveF（ast 2→0）**；
  **i19：cross 2→3，alapE（ast 2→0）**——i09/i19 为 F-first ast 裁定的
  一致执行（新候选找到旧家族够不到的锚全清画布，同 #5 的 i00/i06/i19
  交易族），corpus cross 表如实记 UP。其余板几何零漂移。bullwhip-10
  BEST 保持（rowmoveF vis 0 但 ast 2 输 F 门）。成本：+2 候选×探针
  ≈ +120s/阶梯板（i00 288s / i05 285s）。
- **诚实登记（卡转向的完整证据链）**：①**目标板未破**——i00/i05 交付与
  登记态相同（候选们 vis 2-5 / ast 0-2，手排真值 vis 0+锚全清）；分区
  移动（整分区镜像/单节点爬）够不着。②**owner 手拖件对账（i00，导出
  JSON 回放）**：router 理论交叉 0 + vis 2（fan 2）+ ast 0——手排可达
  0 理论交叉实锤；**其分区喂回引擎几何（pitch 80+行内序）交付 vis 1**
  vs 引擎最优 4——分区是真实杠杆但不是主杠杆。③**owner 方法揭示**：
  手排方法论=平面嵌入优先（0 交叉由构造保证）→ 空间不够扩大三角形内部
  （面扩展保卡位/锚位）→ 交叉消除后才做平行/垂直对齐——**分层行优先的
  搜索空间本身是次优的**。④**平面化机器侦察**：planar.py/planarized.py
  已存在（M1-A 期），但三重排除——只接 n>10 portfolio（**n≤10 阶梯从未
  见过它**）、密度门+惰性触发、阶梯 `_route_candidate` 自带 polish 会
  抹嵌入（M1-A.2 教训只在 portfolio 落实）——**「采纳即输」的机制本体**。
  实测 i00 生成器嵌入（AS GENERATED）交付 vis 2/ast 2（vs 阶梯最优 4）
  ——方向有效、质量缺口在面扩展（owner 手法未入码）。⑤**§C3 死锁指出**：
  家族开放门槛隐含「候选族先被公平接线」，三重排除违反之——owner 手拖
  第一次给出人工收益证据（vis 0-1 vs 4），死锁打破；修正=接线（Part A）
  + 面扩展入生成器（Part B）+ 对齐后处理（Part C）。
- **下卡（夜班主杠杆）**：Part A 平面化候选接入 n≤10 阶梯（AS GENERATED
  路由，禁 polish）→ 登记 #8；Part B 面扩展（验收线=ast 残留 2→0，owner
  手拖件为锚）；Part C 对齐后处理。

## 登记 #8 · 平面化候选接入质量档阶梯（owner 方法入引擎，2026-12-21 凌晨，854fa36）

- **批准来源**：owner 12-20 21:04 方法揭示（平面嵌入优先 + 扩大三角形内部
  空间 + 交叉消除后对齐）与 22:14 夜班全权授权；#7 的卡转向（Part A）。
  全量 pytest 406 过/1 跳（scalability 按协议单跑 PASS，303s 总时长）。
- **变更内容**：run_planarized（M1-A 期机器，确定性无 RNG）接入 n≤10 质量
  档阶梯（top-2 候选），**AS GENERATED 契约**——route_all + joint_reroute
  于嵌入自身坐标，**全程无 polish**（M1-A.2：行词汇搜索会抹掉嵌入，「采纳
  即输」机制本体）——第三重排除（n≤10 从未见过平面化候选）就此修复。候选
  经交付口径探针诚实竞争；生成器失败=诚实地缺席台账。
- **两腿口径**：43 图 × 2 腿，HEAD 854fa36，**六件套 sha256 双腿全同
  （DETERMINISM OK）**。产物 = `w0/dbg4/v21-s1/sweep43-post854fa36/`。
  基线 = post9ba8b06/leg1（覆盖 #7+#8 两卡累计效应；版本串机械漂移见
  #6 注记）。
- **汇总**：grade 面不变（20 best）。**planarF0 拿下三板**：
  - i01：交付 **ast 0 / vis 1**（旧最优 reorderB vis 2）——双轴严格改善，
    cross 2→1
  - i10：交付 **ast 0 / vis 1**（旧最优 vis 2）——双轴严格改善，cross 2→1
  - i19：交付 **ast 0 / vis 2**（reorderB ast 2/vis 2）——同交叉锚位修通，
    #7 的 cross 回退翻正（2→2）
  i04 的 alapE 收益保持（4→3）；i09 的裁定交易保持（rowmoveF，ast 2→0，
  cross 1→3，planarF0 同画布按 index 让位）；其余板零漂移。**零无解释
  回退**。owner 手法（平面嵌入）首次成为语料交付最优画布的来源族。
- **诚实登记**：①**两种机械面扩展实测有害均摘除**（验收线 ast 2→0 未达，
  留 i00）：全局膨胀（按边向量复合非相似变换——共享卡被不一致向量拉扯，
  i00/i05 ast 2→22/30、vis 崩至 9）与面质心外扩（面共享节点被多面质心
  拉扯，i00 ast 2→6、bullwhip ast 0→14）；诊断=纯缩放尺度不变（改不了
  路由离卡角度=ast 残留的本体），owner 手法含手眼全局再平衡，机械逐面
  移动表达不了。②**Part B 改道构造期**：面扩展须在生成器建面时就按卡
  尺寸留内空间（构造口径=评估口径文化），owner 手拖件（i00，理论 0 交叉
  + ast 0）为验收 spec；planarF 现以纯 AS GENERATED 形态保留（i00 上
  ast 2 被 F 门挡，vis 2 的画布在册待 Part B 解锁）。③i00/i05 主墙未破
  （vis 4/4）——行内连续布点+面扩展质量是剩余缺口。④成本：+planarF
  探针 ≈ +60s/阶梯板（i00 292s / i05 226s / bullwhip 198s）。
- **下卡**：Part B 构造期面扩展（按 owner 手法，验收线=i00 planarF
  ast 2→0）+ Part C 对齐后处理；11-20 阶梯扩展（决赛圈探针守卫）随
  行指派族一并排期。

## 登记 #9 · 两档构造尺度：面扩展规则落构造口径（2026-12-21 午，de34fa6）

- **批准来源**：#8 的 Part B 转向（构造期面扩展，owner 手法入构造）+
  12-20 夜班授权延续。全量 pytest 406 过/1 跳（scalability 按协议单跑
  PASS，306s）。
- **变更内容**：①`run_planarized` 增 `lc_scale` 参数（膨胀 pitch/
  card_gap/gap_col——**构造自适应**，打包按更大间距重新构造，非尺度不变
  后处理）；②阶梯 planarF 按两档构造尺度枚举（紧排 1.0 + 面扩展 1.5，
  各取第一候选，AS GENERATED 契约不变）。验收线（i00 planarF ast 2→0）
  于 1.5 达成。
- **两腿口径**：43 图 × 2 腿，HEAD de34fa6，**逐图六件套 sha256 双腿全同
  （DETERMINISM OK）**。产物 = `w0/dbg4/v21-s1/sweep43-postde34fa6/`。
  基线 = sweep43-post854fa36（隔离本卡）。
- **汇总**：漂移 14 板——**仅 i00 真实几何漂移**（geometry_report+demo，
  **cross 3→2、vis 3**：winner=planarF1.5（ast 0/vis 3）胜 barycenterX
  的 vis 4——i00 自 #5 以来首次推进）；其余 13 张阶梯板为台账形状漂移
  （两新候选条目），cross 全持平；grade 面不变（20 best）。
- **诚实登记**：①**i05 露出零交叉画布**：planarF1.5 交付 vis 0（！）
  但 ast 4（2 条边端点未锚）、planarF1.0 trial 理论 0——best 门只剩
  锚位一道墙，下一卡靶=构造期锚位协调（生成器建面时给卡邻域留锚位
  空间）或交互件二次拖拽取真值。②bullwhip-10 BEST 保持（reorderB@0；
  planarF1.5 ast 8 输 F 门）。③成本：+1 生成器+探针每 scale
  ≈ +60s/阶梯板（i00 175s / i05 172s / bullwhip 180s）。
- **下卡**：i05 构造期锚位协调（vis 0 画布的 ast 4→0 = n≤10 墙第二张
  BEST 候选）；随后 11-20 阶梯扩展（决赛圈探针守卫，climate 差 1 交叉）。

## 登记 #10 · faryG 质心嵌入语料大捷 + Part C 对齐变体首切（2026-12-22 凌晨，b8b7caf+87dd8f1）

- **批准来源**：owner 12-21 18:04「继续」+ 20:22「继续人机交互」（四板拖
  拽批量供真值）+ 00:02 夜班授权。全量 pytest 406 过/1 跳（scalability
  solo PASS）+ v21 套 16/16（i00 断言更新到登记态）。
- **变更内容**：①`run_fary`——Tutte/Fáry 质心嵌入构造模式（外界面钉凸
  多边形、内部顶点收敛邻居质心，直线无交叉由构造保证；Tutte 1963；复用
  删除集/桥剪枝/重插评分机器，剪枝节点停靠条补全）；接入阶梯为 faryG
  候选（AS GENERATED 同契约）。②Part C 对齐变体首切（faryA）——行带聚
  类+均匀 pitch+24px 列吸附+行内冲突修复，探针裁决，raw/aligned 双候选
  竞争。③i00 断言更新（best-observed 0 = 登记态 #8/#9）。
- **两腿口径**：43 图 × 2 腿，HEAD 87dd8f1，**逐图六件套 sha256 双腿全同
  （DETERMINISM OK）**。产物 = `w0/dbg4/v21-s1/sweep43-post87dd8f1/`。
  基线 = sweep43-postde34fa6（隔离 #10 两卡）。
- **汇总（语料大捷）**：漂移 14 板，**零回退**：**i01/i05/i07 cross→0、
  i12 cross 3→0（全消）、i16 3→1、i06 2→1**（coincidence 门同修）；其余
  板台账形状漂移。grade 面仍 20 best——fary 画布全部卡在同一道形态门
  **cv_le_035**（NN 距离均匀性；i01/i07 另有 pitch_uniform/column_snap24，
  对齐变体可修但 i01 的对齐破坏了 2 个锚位 ast 2→raw 胜）。
- **诚实登记**：①**fary 质心嵌入三板 floor 全清**（i05/i01/i07 交付
  vis 0/cross 0/ast 0/coincide 0/press 0——阶梯 winner=faryG0，全面胜过
  行词汇候选族）+ i00 vis 0（ast 4 待解）+ i10 vis 1/ast 2（近真值）；
  owner 手法（平面嵌入+质心）正式成为引擎最优画布来源。②**Part C 首切
  的对齐变体在 i05 赢比较器**（O_form 改善、vis 0/ast 0 保持——raw 落
  台账兜底）；i01 的对齐破锚（ast 2）、i07 打平（index 保 raw）——对齐
  的保锚性质未解。③**cv 诊断（精确）**：spacing_cv=每卡最近邻距离 CV
  （二维欧氏）——fary 画布全错位（无可聚类重合），NN 方差来自有机排布
  本身；行均匀+列吸附不够，**NN 均匀化才是正体**（owner 手眼的等间距
  再平衡）。④i11 fary 无候选（箱体清距 60 轮放大未收敛——嵌入过密，
  待诊断）。⑤成本：+fary 生成器+探针+对齐探针 ≈ +90s/阶梯板（i05
  360s / i01 699s / bullwhip 430s）。
- **下卡（夜班#2 主杠杆）**：Part C 正体=列对齐网格（列聚类→等距重排+
  均匀 pitch+带内行距≥pitch→NN 均匀→cv 过）——四板 0 交叉画布
  （i01/i05/i07/i12）的 BEST 转化依赖此卡。

## 登记 #11 · cv 感知比较器 + faryR 最后一步抛光：i07 转 BEST（2026-12-22，62ab570+87dd8f1 测试修正）

- **批准来源**：owner 12-21 20:22「继续人机交互」与 22:14 夜班授权的延续
  （Part C 正体=cv 信号的机械化）。全量 pytest 406 过/1 跳（scalability
  solo PASS）+ v21 套 16/16（i00 断言更新至登记态）。
- **变更内容**：①**比较器 cv 感知**：交付探针返回 spacing_cv；四层评分
  元组插 cv 门旗标（cv ≤ 0.35 过门）——**旗标位序=vis 之后（Q1 交叉
  优先、cv 作 vis 平手裁决；初版插 vis 前被实测纠偏：i12 上 cv 过但
  3 交叉的画布压过 0 交叉 cv 未过的——旗标序即优先序）**；②faryR 最
  后一步抛光：fary 族 floor 清画布（vis 0/ast 0/press 0）中 NN-CV 最
  低者 → cv 驱动有界微移（±8-48px 18 种、2 sweeps）+ router 相对判据
  （交叉/锚失败不得超基线）→ 通过者以 faryR 进 ledger 竞争；③i00 断
  言更新（best-observed ≥0 = 登记态 #8/#9）。
- **两腿口径**：43 图 × 2 腿，HEAD 62ab570（+87dd8f1 测试修正），逐图
  六件套 sha256 双腿全同（DETERMINISM OK）。产物 =
  `w0/dbg4/v21-s1/sweep43-post62ab570/`。基线 = post87dd8f1（隔离本卡）。
- **汇总**：grade 面 **20→21 best**（**i07 uncertified→best**——faryR
  抛光 cv 落 0.35 门内，vis 0/ast 0 保持）；**交叉 UP 3 板如实**：
  i01 0→1、i05 0→1、i06 1→2（run_fary 重建几何漂移 + cv 感知重选的
  两面账）；其余板台账/cv 字段漂移；bullwhip-10 BEST 保持。
- **诚实登记**：①**i12 的 faryR 未产出候选待诊断**——诊断脚本实测其
  搜索景观丰富（15 个 judge-pass 改进 cv 0.423→0.223）而 wired 版未
  复现（起点坐标/判据基线的差异待查——i12 是 cv 转化的下一个最近板）。
  ②**i05/i01 交付 vis 1 = run_fary 重建几何漂移**（cca4efb 重建版与
  sweep 时工作树版本的分离轨迹细节差异——#10 登记态为 sweep 时行为；
  重建版行为忠实性验证当时只对了 winner/cross/vis 三项，ledger 内部
  漂移本轮显形）。③cv 门机械近似五连败记录在案（#8-#9：行均匀/列网格/
  NN 松弛/尺度全扫/y 错位）——**唯一成功路径 = 构造期约束 + 比较器
  cv 信号 + faryR 微移抛光（本卡三件套）**。④成本：+faryR 搜索
  ≈ +60-90s/阶梯板（i05 187s / i01 224s / i12 255s）。
- **下卡**：①i12 faryR 未产出诊断（最近转化点）；②i05/i01 vis 漂移
  归因（run_fary 几何）；③11-20 阶梯扩展（climate 差 1 交叉）；
  ④Kuratowski 见证进证书；⑤Part C 正体（形态假设枚举 + planar 对齐
  口径，owner 方法论 12-22 细化版）。
- **12-22 夜补注（承接会话实测复核，e99357c 后）**：①**归因修正**：
  交叉 UP 3 板（i01/i05/i06）两轮 winner 实测同为 layered（两轮
  certificate placement 字段一致）——fary 族两轮均未进交付，「run_fary
  重建几何漂移」对这三板**不适用**，诚实登记②相应作废；主因 = cv 感
  知评分元组改判 layered 内部候选选择（Q1 平手裁决位序变化）——下卡
  ②改为「cv 元组对 layered 候选选择的改判复盘」。②**双跑口径补注**：
  leg2 于 12-22 20:23 起中断（前会话关闭连带），承接会话 20:40 以
  resume 脚本补跑缺失 19 板（21:38 完）；现 manifest-leg2.json（head
  记 e99357c = 62ab570 + planarized.py overlap-deficit 推距补提交——
  leg1 实跑所依赖的工作树变体按「登记态代码随 sweep 提交」铁律补登
  记）为补跑产物，代码内容与 leg1 实跑一致；**DETERMINISM OK 以 21:38
  最终态实测为准：43 板六件套 sha256 双腿字节全同**（本条目落册时点
  leg2 未完，原声称以补跑实测背书）。③tragedycloud-10 两轮 rc=1 全
  null = fixture DSL 解析既有失败（`price -> - demand` 行 dsl.py:119
  拒收，非回归，null=null 不影响 determinism）。④grade face 20→21
  复核：baseline leg1 best=20 → 本轮 leg1/leg2 双腿 best=21，一致。
- **12-22 深夜二次勘误（下卡①诊断实锤，22:07 owner 授权夜班推进）**：
  ①**faryR 从未运行**：faryR 段（layout_auto.py:4330）读 `_ledger`，
  而 `_ledger` 全文件唯一赋值点在 4456（faryR 段之后）——`_detect_mode`
  单次顺序流中 NameError 被 4440 `except Exception: pass` 吞掉，每板
  必现；43 板 `v21.selection.ledger` 中 faryR 计数 = 0。上文补注①
  「cv 元组对 layered 候选选择的改判」中「layered 内部候选」表述作废
  （certificate placement = 管线阶段名，非 ledger 候选名——候选名真
  身在 `v21.selection.winner/ledger`）。②**i07 转 best 真因 = faryA0
  自身 cv 0.271 过门**（cv 感知比较器战果）——本条目「faryR 抛光 cv
  落 0.35 门内」为误归因，faryR 战果实为 0。③**交叉 UP 3 板根因分
  流**（`v21.selection.winner` 两轮对比）：i01 faryG0(x0)→planarF1.0
  (x1)、i06 faryA0(x1)→barycenterC(x2) = **cv 元组跨族改判**；i05
  faryA0(x0)→faryA0(x1) = **同名候选几何漂移**（run_fary (b) 原版 vs
  恢复版实现差）——两类混合；上文补注①「几何漂移不适用」对 i05 不
  成立，予以更正。④修复卡 A 已启动：faryR 段移至 `_ledger` 构建后、
  产出候选直接进 ledger 竞争（faryR 激活；i12 = cv 0.423 最近转化
  板，faryR 压 cv 进 0.35 门则转 best 可期）。

## 登记 #12 · faryR 激活：修 NameError 静默吞，i07/i12 双板转 faryR winner（2026-12-23 凌晨，20789f9）

- **批准来源**：owner 12-22 22:07「开工吧。你全力推进，我睡觉了」
  （卡 B 勘误 + 卡 A faryR 激活夜班授权）。
- **根因回顾**：faryR 段原位于 `_ledger` 赋值之前，读未定义变量被
  `except Exception: pass` 无声吞——43 板 ledger 中 faryR 计数 0
  （#11 深夜二次勘误 21e726e 实锤）。修复 = 段移至 delivered-caliber
  ledger 构建循环之后、`_win` 选择之前，候选以同款 probe 口径 append
  进 `_cands/_scores/_ledger` 三平行数组参与竞争；router 相对判据不
  变（交叉/锚不得恶化 + snap failures 0 + 箱体清距硬检）。
- **验证**：pytest 407 passed / 1 skipped（51:39，含 faryR 抛光开
  销）；43×2 双跑 DETERMINISM OK（43 板六件套 sha256 双腿字节全同）；
  drift vs post62ab570 仅 2 板（i07/i12——恰为 faryR 激活板，其余
  41 板字节不变 = floor 候选池空则 faryR 不激活，天然窄口径）。
- **汇总**：**faryR 进 ledger 2 板、胜出 2 板**：i07 faryA0 cv 0.271
  → faryR cv **0.243**（保持 best——cv 门内进一步均匀化）；i12
  faryA0 cv 0.423 → faryR cv **0.395**（仍 uncertified——0.395 卡
  0.35 门）。**grade face 21 best 持平；交叉 UP = 0；零回退**
  （i01/i05/i06 交叉与 grade 全部持平）。
- **诚实登记**：①**i12 未转 best**——wired faryR 的有界微移邻域
  （±8-48px 18 种、2 sweeps、逐卡顺序）与诊断脚本自由搜索（15
  judge-pass 至 0.223）的差距 = 搜索覆盖差非判据差，是下卡①的
  直接目标；②i07/i12 rc 0→1（交付末尾 non-fatal，certificate 与
  六件套完整产出、字节级确定性不受影响；random 板族既有 rc=1 形
  态，本两板新入列的具体 raise 点待定性）；③引擎首次反哺链条补
  全：i07 由「faryA0 直接过门」变为「faryR 抛光后过门」，owner 手
  排 CV 方法论（NN 均匀化）在引擎侧机械化落地。
- **下卡**：①i12 faryR 搜索覆盖扩展（更宽邻域/多起点，目标 cv
  ≤0.35 转 best——最近转化板）；②11-20 阶梯扩展（climate 差 1 交
  叉）；③Kuratowski 见证进证书；④Part C 正体（形态假设枚举 +
  planar 对齐口径）；⑤cv 元组改判复盘沉淀（i01/i06 跨族改判口径）。
- **12-23 补注（rc=1 定性闭环）**：i07/i12 rc 0→1 = **faryR 均匀化形
  态触发既有检查 6a uniform row pitch + 9 placement regularity
  （pitch uniform False）fail=2 → main 返回 1 的设计行为**（rc 语义
  =有 fail 项，非崩溃；手动复现 exit=1 无 traceback，产物六件套完
  整且与 sweep 腿字节一致）。本质 = **cv 均匀化（NN 距离）与行距整
  齐（uniform pitch）两评级口径冲突的显形**——faryR 把 i07 画布压
  至 1152×608（上轮 ×624，-16px 更紧凑、cv 0.243）的代价是 80px 行
  距破坏。呼应 owner 12-22「评级或需 planar 对齐专用口径（ring 先
  例）」预判：cv 均匀化形态（owner i12 手排样板 CV 0.069 同族）需
  要专用评级口径，否则 best 板将因 regularity fail 永远挂 rc=1。
  下卡⑥新增：**planar/cv 均匀化形态的专用评级口径**（与 ⑤Part C
  正体同源）。

## 登记 #13 · faryR 搜索覆盖扩展：i12 转 BEST（cv 0.395→0.02），grade face 21→22（2026-12-25 凌晨，47f5481）

- **承接**：#12 下卡①（i12 faryR 搜索覆盖扩展，目标 cv ≤0.35 转
  best）。owner 12-24 22:51 开新会话指令「接 stdraw20-v21-s1-impl」。
- **根因实锤（旧搜索为何弱）**：旧 faryR 微移每 sweep 接受 1 步即跳
  出卡遍历（`if _improved: break` 位于卡循环头）——2 sweeps 全程最
  多 2 步移动、单起点（floor 池 trial NN-CV 最低 1 个）、18 邻域
  （±8-48 轴向 + ±16/24 对角）→ i12 从 faryA0 0.423 只挪到 0.395
  （2 步各 ~0.014）。#12 已证自由搜索空间至 0.223——覆盖差非判据差。
- **改动（47f5481，layout_auto.py faryR 段重构）**：多起点（floor
  池按 trial NN-CV 升序 top-3，ledger 序 tie-break）逐一起点独立搜
  索；全卡扫描不早停（每 sweep 遍历全部卡的移动，≤n 步/sweep）；
  sweeps 2→6（无改善即收敛）；邻域 18→30（轴向 ±8/16/24/48/64/96 +
  对角 ±8/16/24/32/48/64）；**24px 列吸附双保险门**（诚实登记②）。
  接受判据不变：cv 步降 ≥0.005、箱体清距硬检、router 交叉不超起点
  基线、snap failures 0；全程确定性（固定 move 序 × 卡 id 序，无
  RNG），起点 cv 平手取最低 cv 后按 ledger 序。
- **smoke 两轮（graph.json 入口单板，w0/dbg4/v21-s1/smoke-post13/）**：
  第一轮（无 snap 门）i12 cv 0.395→**0.02** 转 best ✓；i07 cv
  0.243→0.019 但 **column_snap24 拉散至 <0.60 崩 best 判据**（n≤10
  档 grade_note=not best → uncertified）✗ —— 纯 cv 驱动宽搜索会以
  列结构换均匀性。第二轮（snap 门落地）i12/i07 双板 cv **0.02**、
  column_snap24=true、双 **best** ✓。
- **验证（43×2 双跑 sweep43-post13，--baseline sweep43-postfaryr）**：
  DETERMINISM OK 43 板字节全同；**drift 仅 2 板**（i07/i12，其余 41
  板字节不变）；i07 best→best（cv 0.243→**0.02**，升质量保档）、
  i12 **uncertified→best**（cv 0.395→**0.02**，双跨 0.35 门——较
  #12 目标 ≤0.35 大幅超额，低于 owner 手排样板 0.069）；交叉 0→0；
  **grade face 21→22**（best 22 / uncertified 20 / None 1
  tragedycloud 既有 DSL 败）。
- **诚实登记**：①**pytest 环境性失败定性**——全量 pytest（与双跑
  并行）test_scalability FAIL wall-clock 374.8s > 300s；与双跑并行
  的单跑同样 FAIL；双跑收口后 quiet 单跑 **PASS**、CLI quiet 实测
  n20 单次布局 **250.5s ≤ 300s**。**归因闭环：n20 的 v21 certificate
  无 selection 键（n20 不走质量阶梯，faryR 深搜索代码路径未激活）
  ——374.8s 与本卡改动无关，纯 CPU 竞争**（跑批多进程管线吃满
  24 核）。教训：**pytest（尤其 wall-clock 断言）与跑批必须错峰**。
  quiet 实测 250.5s 较测试注释历史 quiet 值 122.5s 翻倍（预算内、
  原因未查、Hermes kernel runner 0.4 核常驻背景），登记为观察项：
  若未来 quiet 值逼近 300s 需重审 n20 预算。②**snap24 双保险门**：
  逐步硬门（移动后 snap24<0.60 即拒绝该步）+ 产出终态门（faryR 候
  选 snap24<0.60 不入 ledger——防低 cv 崩 snap 的 faryR 在比较器压
  过他板 best）；口径=metrics.column_snap24_rate（盒左缘 x%24、EPS
  1e-9，与评级同源）。③i07/i12 rc=1 维持（6a uniform pitch + 9
  regularity fail=2 设计行为，#12 补注定性不重复）；planar/cv 均匀
  化专用评级口径仍为下卡⑥。④n>10 深搜索成本预案（faryR 限 n≤10）
  经 drift 面论证暂不需要：43 板语料 n>10 板在深搜索下字节未变
  （floor 池空或产出未赢），未来 11-20 阶梯板若出现 floor 池非空 +
  faryR 激活，需重审其 Router 试探成本（观察项，与观察项①同审）。
- **下卡**（#12 队列演进）：②11-20 阶梯扩展（climate 差 1 交叉）；
  ③Kuratowski 见证进证书；④Part C 正体；⑤cv 元组改判复盘沉淀
  （i01/i06 跨族改判口径）；⑥planar/cv 均匀化专用评级口径（best
  板 rc=1 挂账随 i12 入列增至 2 板，优先级上调）。

## 登记 #14 · NN 均匀化形态专用评级口径：6a/9 形态分叉，best 板 rc 清零（2026-12-25 中午，3674955）

- **承接**：#13 下卡⑥（planar/cv 均匀化专用评级口径）。owner
  12-25 11:58「按你推荐做」（推荐序=⑥优先，rc=1 挂账 2 板）。
- **问题定义**：cv 均匀化形态（owner NN 均匀化方法论的手排样板 /
  引擎侧 faryR 产物）行距**刻意**不齐但 NN 距离均匀——被行距尺
  （check 层 6a uniform row pitch + 9 simple-graph regularity =
  pitch_ok AND snap≥0.6）永远挂 rc=1，而评级层 grade=best（metrics
  best 判据不含 pitch_uniform）。i07/i12 双板 best 永挂 rc=1
  （#12 定性、#13 挂账），语义倒挂：最好的板 rc 非 0。owner 12-22
  「评级或需 planar 对齐专用口径（ring 先例）」预判兑现。
- **口径设计（3674955，stdraw/check.py）**：**几何识别**（交付坐标、
  metrics.spacing_cv 同源：全节点中心距 NN 距离 CV）且仅通用形态
  分支（排除 ring/column/comb/bowtie/spine-wing/manual 各自专用口
  径）；识别 = 行距不齐 AND NN-CV≤0.35（cv 门同源）。识别命中：
  6a → **N/A pass**（ring/manual 先例格式），detail 注明 NN-CV 与
  「row pitch non-uniform by design」；9 → **判 NN-CV 门 + snap24
  ≥0.60**（列结构仍为 best 必要门，snap<0.6 照旧 fail）。**评级层
  零改动**：gates.pitch_uniform 保持诚实（False 如实）、grade/gates
  判据零变化——只收敛 rc 诊断面；乱板（NN-CV>0.35）与 snap<0.6 板
  照旧 fail，口径不放松真乱。
- **触发面实测（postfaryr 基线逐板扫描）**：新口径翻绿面 = 精确
  i07/i12 两板（行距不齐+NN-CV≤0.35+snap≥0.6 三条件齐）；i00/i10/
  i19（NN-CV 0.51/0.63/0.60 真乱）照旧 fail；i01（行距齐但 snap
  <0.6）不触发；i04/i05/i09（crossings/6b fail）与本卡无关照旧。
- **验证（43×2 双跑 sweep43-post14 --baseline sweep43-post13）**：
  DETERMINISM OK 43 板字节全同；**drift 仅 2 板且仅 geometry_report.
  json 一件**（i07/i12——certificate 六件套其余全不变=评级层零改
  动承诺兑现）；grade best→best 持平、交叉 0→0；**i07/i12 fail
  2→0、rc 1→0**（6a=uniform-spacing N/A NN-CV=0.020；9=snap
  0.80/0.70）；**rc=1 面与基线逐板一致**（i00/i01/i04/i05/i09/
  i10/i19/tragedycloud 照旧——各自 fail 项与 #13 相同）；grade
  face **22 不变**；smoke 四板（i12/i07/i00/arms-race）全中
  （smoke-post14/）。
- **诚实登记**：①本口径是**诊断面口径修正非评级放宽**——best/
  certified 判据一字未动；certificate 层 pitch_uniform gate 仍
  False 如实记录行距形态；若未来需要「行距整齐」作为独立质量维度，
  应走新 gate 而非复活旧尺。②识别阈值 0.35 与 cv 门同源（cv 门若
  调整需联动复审本识别）。③n>10 通用板同享该识别（形态判据与 n
  无关）；43 板 n>10 板无触发面（全部行距齐或非通用形态）。④
  i05 的 6b fail（坐标奇数）是另一张既有账（与 #13 相同，未顺手
  修——已知既有问题清单原则）。⑤pytest 全量按 #13 错峰铁律排在
  双跑收口后执行：**407 passed / 1 skipped（quiet，53:52）**——
  与 #12/#13 基线一致，check.py 口径改动零测试影响，test_scalability
  绿（错峰生效）。
- **下卡**（#14 演进队列）：②11-20 阶梯扩展（climate 差 1 交叉）；
  ③Kuratowski 见证进证书；④Part C 正体；⑤cv 元组改判复盘沉淀
  （i01/i06）。⑥**本卡收口**——rc=1 挂账板余 8 板全部为非均匀化
  形态既有项（crossings/6b/真乱/snap<0.6/DSL 败），无形态口径债。

## 登记 #15 · 11-20 档侦察 + fary arm 负结果 + 手排回放 best（2026-12-25，caab6a8）

- **承接**：#14 下卡②（11-20 阶梯扩展，climate 差 1 交叉）。
- **climate 现状实测**（smoke-climate-post14）：visual **3**（certified_b
  需 ≤2，差 1）、卫生门全清（press 0 / clear 16.3 / 锚 0）、cv 0.087 /
  snap24 0.944；**CP-SAT proven optimal**（solver_status=optimal
  @8det）——3 交叉是 layered 构造极限，非预算问题。
- **结构性发现**：n=18 **不走 v21 质量阶梯**（v21.selection 缺失）——
  五天 ladder 级改进（#7-#13）对 11-20 档零作用；n>10 走 **portfolio
  finalists**（layered/graphviz dot/neato/topology/stress，quick_score
  字典序 + Phase B 全管线 delivered 比较、challenger 严格采纳 tie 保
  layered）；M1-A dense arm 已有 planarized 接入（climate 交付 9 惨败
  旧账）。五候选家族交付全貌：layered=3（CP-SAT 最优）/ dot=3
  （tie 保 layered）/ planar=9 / topology=14 / stress=8。
- **fary arm（caab6a8）**：M1-A arm 内增补 run_fary 候选（AS
  GENERATED 不抹嵌入、delivered 口径、严格采纳）。**负结果**：
  climate 交付 (锚2, vis9, fan2)——预筛 trial 4 对经 repair 链翻倍
  至 9，与 planarized（0 pre-polish→9）同病。**根因定性（结构性）**：
  嵌入族自由坐标布点与 dense 交付管线（anchor_snap dense probe +
  repair chain）系统性冲突；layered 家族与此管线共生演化。**机制
  留置**：诚实缺席+严格采纳+tie 保 layered，43 板语料全 n≤10 不
  触发——**双跑 sweep43-post15 --baseline post14：DETERMINISM OK
  43 板字节全同、DRIFT 0 figures（零扰动铁证）**。
- **手排回放 best（本登记最大战果）**：owner 12-19 手排
  climate-policy-manual-layout.json（清洗 2 处旧格式：1 条 'n' 边型
  →straight、6 个 g4/g5/g7 旧格锚→置空让 anchor_snap 自选）回放
  当前交付管线：**visual 0 / press 0 / clear 20.3 / 锚 0 / cv 0.263 /
  14 checks 全过 rc=0 → grade best（gates 无一 false）**。**改写卡②
  性质**：引擎候选穷尽到不了 ≤2，但解空间存在 0 交叉过交付链布点
  ——11-20 档真值从「差 1 交叉」推到「0 交叉 best」。**根因修正**：
  过不了交付链的是机械嵌入布点（分离推距+自由坐标）；owner 手排是
  行列对齐规律结构，天然适配 anchor_snap/repair 链。
- **诚实登记**：①fary arm 负结果如实，机制留置理由=对其他 dense 板
  是零风险机会（不赢不采纳），成本仅 arm 触发时付；②手排回放
  best 是 manual-assisted 口径（engine=manual），不算引擎自动达成
  ——分档令「11-20=80%（certified_b 靶）」的引擎侧验收仍未达成；
  ③卡②引擎侧路线已穷尽五家族，剩余杠杆=（a）manual-layout 候选
  进 portfolio（--portfolio-manual 传入，manual-assisted 一键 best）
  或（b）手排行列规律提取进构造期（Part C 方向大卡）——**待 owner
  裁定**（已当面提交 a/b 选项）；④旧格式清洗脚本内联在会话，若
  （a）落地需将格式迁移固化（'n'→straight、旧格锚→None）。
  ⑤pytest 全量（错峰 quiet）：**407 passed / 1 skipped（31:18）**
  ——与基线一致，fary arm 增补零测试影响。
- **下卡**（#15 演进队列）：②′11-20 档引擎侧路径待 owner 裁定
  （a/b 见上）；③Kuratowski 见证进证书；④Part C 正体（吸收（b）
  后可能合并）；⑤cv 元组改判复盘沉淀。

## 登记 #16 · 手排进 portfolio（--portfolio-manual）：climate 一键 certified_b，11-20 档 target 达成（manual-assisted）（2026-12-26 凌晨，69e6f0d）

- **承接**：#15 卡②′路径 a（owner 12-25 21:28「按你推荐做」裁定：
  a 现在做 + router-in-loop 立项下下卡）。
- **实现（69e6f0d）**：`AutoConfig.portfolio_manual` 字段 + M1-A
  finalist 段 manual arm（`--portfolio-manual <json>`；**不被 dense
  gate 挡**——显式传手排=owner 指令；不进 cheap cands——§7.2 跨族
  不可比）+ `migrate_manual_for_portfolio` 格式迁移固化（edge style
  'n'→straight、g4+ 旧格锚→None；#15 诚实项④兑现）+
  `_delivered_defects` 增 `_manual` 透传（进入路由层**用户锚权威**
  路径，与 --from-layout 回放完全同口径）。AS GENERATED：手排布点
  永不做行词汇搜索；严格采纳、tie 保 layered。
- **两轮迭代如实**：坐标-only 版 manual-arc=(0,0,0,**1**,**1**)——
  锚自选（edgerules 预分配）vs 手排标注差 1 vis+1 fan；锚标注透传
  后 **(0,0,0,0,0)**——与 --from-layout 回放完全同口径。
- **climate 端到端（smoke-climate-pmanual2）**：portfolio_winner=
  **manual** → visual **0** / fan **0** / press 0 / clear 18.4 / 锚 0
  → **grade certified_b**——**分档令 11-20 档 target（80% 档）达成**
  （manual-assisted 口径如实；真值样本=owner 12-19 手排）。
- **可翻译性实验负结果（exp_climate_fary_align）**：faryG0 + 行列
  聚类对齐（owner「对齐≠等距」口径：手排 8 行 6 列/行距 65-150px
  自由/行内 y 容差 ≤12px；三组容差梯度）交付五元组与 raw **逐字相
  同** (锚2, vis9, fan2)；大容差产生箱体重叠。**布点级对齐救不了
  嵌入族**——手排本质=布点+路由的**联合解**（拓扑层面先消交叉，
  布点让边短而直），不是可后处理的属性；平面性也非必要条件（手排
  0 交叉=坐标+路由联合解）。
- **诚实登记**：①best 差额=engine 标签口径——portfolio 采纳后
  engine=cp-sat → metrics 走 layered 分支计算 snap24 rate（0.056
  <0.60 → gate false 阻 best）；回放 engine=manual → snap_rate=None
  N/A 豁免。**同几何不同评级分支**，certified_b 已达标不扩 scope，
  登记为口径观察项。②rc=2（6b 手排坐标奇数 + 9 uniform-spacing
  分支判 snap24<0.60——#14 口径正常工作）=手排不做网格吸附的诚实
  挂账，与 i05 6b 同类。③零扰动验证：43×2 双跑 sweep43-post16
  --baseline post14 = **DETERMINISM OK + DRIFT 0 figures**（无 flag
  时 portfolio_manual=None 字节不变）；pytest **407 passed/1
  skipped（quiet 30:34）**。④owner 手排方法论口述（12-25）已入册
  分析：「先逐步消除交叉构建平面嵌入→调整位置创造空间→无对称规律
  时按水平垂直对齐创造秩序感」=拓扑（交叉消除）→几何（对齐秩序）
  两阶段；机械可翻译口径=行列成员关系+近似对齐（非等距非网格）。
- **下卡**（#16 演进队列）：②″router-in-loop 布点精化——**可行性
  probe 负结果（2026-12-26 凌晨，exp_router_in_loop.py）**：从
  layered 交付布点出发，9 张缺陷边焦点卡 × 单卡移动邻域（小位移
  12 种与扩邻域 36 种含 ±96/对角/行级 ±160）cheap 筛全部零命中
  （324 候选 trial pairs 无一 <3，cheap 层 ~13s 全枚举极便宜）——
  **3 交叉是行指派/layering 级结构刚性**（管线 polish/anneal 已在
  (row,order) 空间收敛到 3 的局部最优；单卡坐标空间到不了 2）。全
  量形态须改搜「行指派/layering 重搜索」组合空间（预算设计完全不
  同），转长期项；③Kuratowski 见证进证书；⑤cv 元组改判复盘沉淀；
  ④Part C 正体（与行指派重搜索可能合并设计）。

## 登记 #17 · Kuratowski 非平面见证进证书 + 43 板平面性普查（2026-12-26 下午，f96a828）

- **承接**：#16 下卡③；已知既有问题 e 兑现（nx kuratowski_subgraph
  见证抽取未接——一行之差的诊断增强）。
- **实现（f96a828，stdraw/metrics.py）**：`_kuratowski_witness`——
  `nx.check_planarity(counterexample=True)` 抽取 K5/K3,3 细分见证
  （节点/边清单 + 分支点度签名判定 kind：6x3=K3,3 细分、5x4=K5
  细分；networkx 失败诚实降级 None）。certificate_auto 接入：非平
  面板加 `out["planarity"]` 块 + 一条 honest_note（「见证内交叉=
  本质交叉，无平面重排可消」）；**平面板无键、证书字节不变**
  （窄口径）。
- **smoke 四板**：i09（非平面）K3,3 细分 11 边见证进证书 ✓；
  climate/arms-race/random-n10（平面）无键 ✓。
- **验证**：43×2 双跑 sweep43-post17 --baseline post16 =
  DETERMINISM OK + **DRIFT 精确 4 板**（i09/i10/i16/i19——各
  certificate.json+demo-2d.html 两件，honest_notes 渲染进 demo；
  grade/cross 逐板持平=纯诊断增强；其余 39 平面板字节不变）；
  pytest **407 passed / 1 skipped（quiet 49:28）**。
- **43 板平面性普查副产物（重要认知，秒级 nx 检查）**：**39 平面 +
  4 非平面**（i09/i10/i16/i19，见证全为 K3,3 细分）。**climate
  （n=18 dense 靶板）为平面图**——其 3 交叉**非本质**（图论存在
  0 交叉嵌入，owner 手排实证）；「行指派/layering 重搜索」大卡获
  得数学目标：找到平面嵌入 = 0 交叉。4 非平面板的交叉含本质成分
  （≥1 对不可消），证书今后自动告知「哪些交叉是排布的、哪些是图
  本身的」。
- **诚实登记**：①见证由 nx counterexample 提供（网络单纯形类算
  法），kind 判定按分支点度签名（细分不变量），非独立实现——nx
  版本升级可能改变见证选取（同为合法 Kuratowski 细分，边集可能
  不同）；②见证块仅诊断，不进任何 gate/grade 判据；③drift 面
  4 板 certificate+demo 的判定依据=平面性（结构性质，非引擎行
  为），长期字节稳定。
- **下卡**（#17 演进队列）：⑤cv 元组改判复盘沉淀；③′行指派/
  layering 重搜索大卡（数学目标已定：平面板零交叉；与 ④Part C
  合并设计）；②″11-20 档纯自动口径（manual-assisted 已达成，
  引擎侧=③′同源）。

## 登记 #18 · cv 元组跨族改判复盘沉淀（2026-12-26 下午，文档卡）

- **承接**：#17 下卡⑤。本卡无代码——把 i01/i06 两次跨族改判的
  证据链与设计教训从散落登记中沉淀为单一口径文档，供比较器后续
  演进引用。
- **改判事实（#11 深夜二次勘误 21e726e 定性，两轮 v21.selection
  winner 对比）**：i01 faryG0(x0)→planarF1.0(x1)、i06 faryA0(x1)
  →barycenterC(x2)——**交叉数上升（x0→x1 / x1→x2）但 cv 元组大
  幅改善，比较器判后者胜**。初版实现曾把 cv 插在 vis 之前，被实
  测纠偏（cv 过但 3 交叉的画布压过 0 交叉 cv 未过的），定版口径
  =**Q1 交叉优先、cv 作 vis 平手裁决**。
- **口径沉淀（比较器演化的五条设计律）**：
  1. **硬门先行**：press/clr/ang/ast 的 flag 位（0/1 化）永远排在
     vis/cv 连续量之前——卫生维度的任何违约都一票否决，cv 不赎买。
  2. **交叉优先、cv 平手裁决**：vis 不同的候选不比 cv（交叉是 Q1
     硬目标）；vis 相同才进 cv_f 位——i01/i06 的「跨族改判」发生
     在 vis 层本就同档（x0/x1/x2 都是候选间可比的小交叉量），判据
     是元组后续位次的字典序，不是 cv 单独越权。
  3. **trial 证据必须 delivered 复核**：i01 实测 incumbent trial 3
     对 → 交付 2 vis，挑战者 trial 1 → 交付 3 vis（非单调改写），
     这是 _ladder_delivered_probe（registry #3 fix）的由来；portfolio
     侧同款教训是 §7.2（cheap scores 跨族不可比）与 M1-A arm。
  4. **cv 的破坏性必须有门**：cv 驱动的搜索/改判会以列结构换均匀
     性（i07 无门版 snap24<0.60 崩 best，#13 snap24 双保险门），
     也会破坏行距整齐（6a/9 fail，#14 用形态专用口径分叉解决，
     评级层不动）——**cv 门+snap 门+形态识别三件套是 cv 家族自由
     度的边界**。
  5. **改判必须留痕**：v21.selection.ledger 全候选 delivered 五元
     组 + winner 记录（#11 误归因教训：certificate placement 字段
     是管线阶段名非候选名，判定必须读 v21.selection.*）。
- **意义**：i01/i06 不是回归（grade 未降、卫生门全清），是「交叉
  略增换布局均匀性大幅改善」的**口径内合法改判**；沉淀本文档后，
  未来比较器任何位次调整都应对照这五条设计律评审，防止 cv 越权
  或卫生赎买回归。
- **下卡**：③′行指派/layering 重搜索大卡（数学目标：平面板零
  交叉；与 ④Part C 合并设计，预算设计后开工——长期项）。

## 登记 #19 · 三阶段计划落痕 + 阶段一 planarT 嵌入候选实验（2026-12-26 晚）

- **承接**：#17 43 板普查（39 平面 + 4 非平面）与 #18 下卡③′的
  前置规划。本条为计划落痕（稽核实证：上一会话 12-26 22:07 的三
  阶段计划仅存在于对话中，仓内无书面记录）。
- **三阶段规划（owner 12-26 22:53 「继续」= 批准按推荐路径开工：
  先落卡、随后阶段一实验）**：
  1. **阶段一 planarT 平面嵌入候选实验**（本卡，成本 ~1h）：nx
     PlanarEmbed → 逐面枚举外圈候选 → Tutte 直线构造 → 交付
     probe。假设：faryG trial 残差是外圈选择问题——平面嵌入空间
     中存在 0 交叉直线实现，引擎候选家族从未系统性搜索过「嵌入级
     」自由度（现行家族都在行/列/网格空间）。验收：43 板 sweep
     face 39 平面板 + climate/credit 两靶板上，几何交叉 0 的板数
     与交付 visual crossings；climate（n=18 dense，手排已实证 0
     交叉可达）为第一信号板。止损：若全部平面板几何 trial 均 >0
     （含全外圈枚举），记录负结果转阶段二；若几何 0 但交付链吞掉
     平面性（router/repair 引入交叉），如 fary 教训，登记归因后
     转阶段二。成败均登记。
  2. **阶段二**：③′行指派/layering 重搜索 + ④Part C 合并设计大
     卡（平面板零交叉为数学目标，预算设计后开工——长期项）。
  3. **阶段三**：观察项清理（engine 标签评级口径裁定 / 4 非平面
     板 K3,3 本质交叉的档位语义）。
- **边界**：阶段一不改管线、不进 portfolio（候选家族化是后续
  feat 卡的事）；实验脚本与产物在仓外 w0（惯例）。
- **阶段一结果（exp_planar_tutte.py，w0/dbg4/v21-s2-planart/，
  22:59–23:05，全 45 板口径）**：nx PlanarEmbed **全外圈枚举**
  （比计划的「最大面」更强——逐面 trial）× Tutte 直线构造 × 严
  格几何交叉计数（共享端点不计），几何 0 的板再过一次真实交付链
  probe（plan_routes→repair_chain→gate_repair→assemble→certifi
  cate）。分板表与 JSON 见 planart-summary.md / planart-merged
  .json。
  - **几何层（核心信号，假设实锤）**：40 平面 / 4 非平面（i09/
    i10/i16/i19 与 #17 一致）/ 1 parse-fail（tragedycloud-10 带
    符号链语法，sweep43 原本 grade=None rc=1，无信号损失）。
    **40 平面板中 36 板存在几何 0 交叉直线嵌入**（90%）；3 板
    （i06/i07/i14）全 face Tutte 系统奇异——诊断=图不连通/割点致
    内点分 2 连通分量（数学必然非 bug，块分解 Tutte 可解，转 1b）；
    1 板（random-n10-i15，8 面全试 min=1）唯一真待查。
  - **climate（n=18 dense 靶板）：几何 0 交叉达成**（10 面中 1
    面 zero trial）——owner 12-25 手排 0 交叉 best 的**机器复现**；
    且与手排方法论「嵌入先行」互证：自由度在嵌入级（外圈选择），
    行/列/网格空间到不了。#16 router-in-loop 的「3 交叉=行指派/
    layering 级结构刚性」结论**精化**：刚性限于 (row,order) 空间
    成立，嵌入级自由度可破。
  - **credit（n=15）：交付层直接 visual=0**——几何 0 trial 的
    缩放坐标过全交付链零交叉，**现成 planarT 候选板**。
  - **交付层缺口（1b 主攻点）**：36 几何 0 板中 16 板交付 visual=
    0，20 板被交付链吞掉平面性（climate 吞到 24 最重；1 交叉板
    5 张：wage-price-spiral/i17/i01/induced-demand/eroding-goals
    ——一步之遥）。归因=自由坐标→卡片锚点体系的缩放映射粗糙 +
    anchor_snap/repair 移动卡片破坏嵌入 + router 绕行。fary 教训
    再次应验：坐标对（几何层）≠交付（管线层）。
- **阶段一验收对照**：假设成立（40 平面中 36 几何 0）；止损条件
  未触发。**阶段一收口，结论=planarT 候选家族立项依据充分**。
- **下卡**：**1b 卡 planarT 候选家族化**（feat，预算设计后开
  工）：①块分解 Tutte（解 i06/i07/i14 奇异 + i15 待查）；②自由
  坐标→卡片锚点体系的映射设计（snapping 保嵌入拓扑）；③交付兼
  容（冻结坐标 router-only 或 planarT-aware repair）；④portfolio
  接入与 trial 口径。先例：credit 一步到位、16 板 visual=0 的
  缩放现状即可作 1b 阶段性事实基线。

## 登记 #20 · 1b 夜班：planarT 交付打通 + #19 三处勘误（2026-12-27 凌晨，owner 23:50 睡觉授权「全力推进」）

- **勘误 #19 三处（诚实登记，证据链=w0/dbg4/v21-s2-planart/）**：
  ①「40 平面中 36 板几何 0」原口径含**退化假 0**——割点/不连通
  图的 Tutte 系统塌缩（内点叠死、零长边不算交叉），加非退化门后
  单 Tutte 真 0 只有 21；②「climate 几何 0=手排机器复现」当时的
  trial 是退化假 0（spread 3.9px），结论**一度不成立**，经本卡三
  层修复链后恢复成立（真 0 面 4 个）；③「credit 交付即 0=现成候
  选板」系退化坐标直通交付、repair 链拉开的产物，**非 Tutte 嵌入
  之功**，撤回。教训入册：**均匀重心 Tutte 的 0 交叉计数必须前置
  非退化门**（MIN_PAIR 分层：平面性层 0.02 vs 卡片 press 层单独
  记录，首轮 0.25 阈值曾错杀 credit 真解 minpair=0.177）。
- **几何层终局（40 平面口径，36/40=90%）**：三层修复链——①外圈
  角度确定性微扰（jitter，定理安全：任意凸外圈保平面）破几何对
  称；②边权微扰（1.0–1.4，破双胞胎但**不保平面须交叉复核**）；
  ③**sep_twins 双胞胎微分离**（相同邻居集的非邻接点对——如
  climate perma/ocean——均匀重心方程**必然精确重合**，外圈扰动
  无法破坏；平面性=开集性质，重合点对沿其邻居质心差的正交方向
  微移 ε=0.15 交叉保持 0，复核后采纳）→ 单 Tutte 真 0 **34/40**；
  径向块拼装（割点扇区展开+放置角 7.5° 网格贪心扫描）再收 i07/
  i14（不连通/割点图）→ **36 板几何 0 实证**。残余 4 板
  bullwhip-10/i06/i11/i18 cross 1–4（子块扇区精扫+双子内分离，
  转 1b-b/观察项）。climate 主块+双桥结构拼装 cross=0。
- **锚体系结论（1b-a 首个实验）**：几何方向推导锚（8 向分类+黄
  金锚错位）→ 浅角违规 anchor_v>0 挂诊断门；**引擎自选锚
  （anchors=null，--from-layout 手排通道）完胜推导**——Tutte 坐
  标+引擎锚自选+router 即可过链。**1b 预算中最重的两项「冻结坐
  标 router-only / planarT-aware repair」均不需要**。
- **交付层终局（--from-layout 全量回放，33 板）**：**visual=0
  32/33**（唯一残余 random-n10-i02 visual=2）、**grade=best 27**
  、press=0 与 anchor_v=0 全绿；6 板 uncertified 但 visual=0（
  差在 FHD 画布 check 8 等诊断面——viewBox 2368×2304 s=0.469<
  0.85，1b-b 自适应缩放项）。**climate：grade=best + visual=0 +
  卫生全清——11-20 档首个纯自动 0 交叉 best**（摆脱 manual-
  assisted 口径；Tutte 坐标+锚自选+现行 router，零管线改动）。
  SKIP：i11/i18（merged 旧口径 min_cross≥1 未触发尝试，其 sep_
  twins 新解待 1b-b 补回放）。
- **意义与下卡**：①「行指派刚性」结论终版——嵌入级自由度 +
  现行交付链兼容，手排方法论「嵌入先行」的机械等价物已找到
  （组合嵌入→ Tutte/块拼装 → 缩放 → 锚自选回放）；②**1b-b
  feat 卡（planarT 家族进 n>10 portfolio）预算大幅缩水**：无需
  修复链改造，只需 AutoConfig arm（planarT 候选生成器=本卡
  w0/tools 链）+严格采纳 tie 保 layered+FHD 自适应缩放；③43×2
  双跑 DRIFT 面预判=仅 planarT 胜出板 drift；4 顽固板优化与
  i11/i18 补回放并入 1b-b。pytest/双跑未跑（纯 w0 工具层实验，
  零仓内代码改动——1b-b feat 前置条件齐备）。

## 登记 #21 · 1b-b feat：planarT 家族进 portfolio，11-20 档纯自动口径达成（2026-12-27 凌晨，c0c641e）

- **承接**：#20 下卡 1b-b；owner 23:50 睡觉授权「全力推进」。
- **feat（c0c641e，+620 行）**：①`stdraw/planar_t.py`——自包含
  候选生成链：nx PlanarEmbed 全外圈 trial × Tutte × 三层修复链
  （jitter/边权/sep_twins，均交叉复核）+ 径向块拼装 fallback +
  **左缘 24 栏格量化**（snap24 门口径=盒左缘 %24 非中心——卡宽
  各异，量化对象必须取左缘；中心量化曾致 snap24=0.0 崩 best 判
  据，#13 双保险门 cp-sat 分支不豁免）+ y 2px 网格（check 6b）+
  FHD 自适应缩放（cap 1300）；②`layout_auto.py` planarT arm——
  manual arm 同构（arc/off 两 mode、AS GENERATED、_skip_placement
  _search=True、严格采纳 tie 保 layered、非平面/无候选零成本退
  让、stderr `[planarT]` 诊断）；③UT 5 件（K4 平面性/双胞胎分
  离/非平面退 None/不连通块拼装/确定性+y 向下口径）。
- **smoke 链（w0/dbg4/v21-s2-planart/feat-smoke-*）**：
  - **climate：grade=best + visual/fan/press/anchors 全零 +
    snap24=0.833 / cv=0.342 过门——11-20 档（n=18 dense）纯自动
    0 交叉 best 达成，摆脱 manual-assisted 口径**（分档令 11-20
    80% 靶的引擎侧验收自此有正样本）。残留 FHD check 8（s=0.823
    差 0.027，诊断面不阻 grade，观察项）。
  - credit：planarT 全零五元组 (0,0,0,0,0) 完胜（chal 5/layered
    6 交叉）→ certified_b。
  - real 三板抽查+**feat 前基线对照**（base-smoke-*，checkout
    c4a8a9a）：antibiotic best 持平 / **education visual 1→0
    planarT 改善** / beer certified_b 持平（planarT 诚实退让）——
    **零降级**，严格采纳机制实证。
- **验证全绿**：43×2 双跑 sweep43-postc0c641e --baseline post17
  = DETERMINISM OK + **DRIFT 0 figures**（sweep face 全 n≤10 不
  走 portfolio=planarT 零触发窄口径兑现，与 #16 manual 空路径
  同款）；pytest **412 passed / 1 skipped**（quiet 31:36，+5=
  planarT UT；错峰铁律执行）。
- **诚实登记**：①双跑未覆盖 n>10 激活面（sweep face 无 n>10
  板）——激活面验证靠 real 三板 smoke+基线对照，全量 real 30 板
  的 drift 面待下次 sweep 扩面；②grade 判据的 cv/snap 门理论上
  可让「visual 更低但 snap 崩」的 planarT winner 拉低 grade——
  左缘量化后 snap24 实测 0.83–1.0，风险已消但未全板证明；③FHD
  check 8 残留（s=0.823 vs 0.85），诊断面；④w0 诊断打印
  `[planarT]` 留在 stderr（观测性，不进证书）。
- **意义**：11-20 档引擎侧验收路径打通（climate best 正样本 +
  education 改善正样本）；「嵌入先行」手排方法论的机械等价物进
  引擎。**下卡**：①全量 real 30 板 drift 面扩跑（下次 sweep）；
  ②4 顽固板（bullwhip-10/i06/i11/i18 cross 1–4）扇区精扫；
  ③FHD cap 微调（1300→1250 或 margin 再收）；④i11/i18 sep_
  twins 解补回放；⑤21-30 档（全非平面）的 certified_c 下限实
  测开题。

## 登记 #22 · real 30 板扩跑：11-20 档整档 80% 达标 + 确定性缺口发现（2026-12-27 上午）

- **承接**：#21 下卡①②③④⑤（owner 08:32「继续推进」）。
- **③FHD 微调止损**：cap 1300→1260 实测 climate gap 0.0（卡重
  叠）→ uncertified——画布尺寸与卡距的权衡在 climate 已到边界，
  **回滚 1300**（smoke3 实证 s=0.823 + grade best）；check 8 转
  长期观察项（FHD 达标与 press 不可兼得的板存在）。
- **④i15 补回放**：sep_twins 救回的最后一块 grade=best +
  visual=0（w0 deliver 门槛改用 recheck 修正口径——旧 merged 口
  径曾把它当 min≥1 跳过）→ **真实口径 33/34 平面板全部交付
  visual=0**。**②顽固板精扫负结果**：rounds=8/全周 3.75° 网格
  无改善（bullwhip-10=4/i06=1/i11=1/i18=1 稳定）——放置角自由
  度已榨干，残余交叉需更深机制（子块内 sep/子块间距重整）转观
  察项，不再耗时。
- **①real 30 板扩跑**（w0/tools/sweep_real30.py，8300s）：**best
  15 / certified_b 9 / uncertified 6 = 24/30 = 80% 板 ≥
  certified_b——分档令 11-20 档「80% 达 certified_b」整档达标
  （纯自动口径，非 manual-assisted）**。planarT 激活面 12/30 板
  （trace 有痕），胜出 10 板（climate/education/healthcare/
  microfinance/product-adoption/startup-engine/traffic/urban-
  growth/workforce-dilution/world-mini——5 best + 4 certified_b
  + world-mini snap24=0.062 仍 certified_b（snap 门只设 best 档）
  ）。uncertified 6 板：5 板真交叉残余（water-energy-food 10/
  burnout 7/emergency 4/fisheries 4/platform 3，dense 板）+
  credit cv=0.512 崩 cv_le_035 门（见下）。
- **★确定性缺口（重要新观察项）**：credit 同代码两跑交付漂移——
  feat-smoke 版 planarT-arc=(0,0,0,0,0) 全零/snap=0.0/certified_b
  vs 扩跑版 (0,0,0,1,1)/snap=0.933/uncertified（cv 0.512 崩门）。
  嫌疑=numpy LAPACK 多线程浮点 reduce 顺序 + 块选择 tie-break
  （max(bcs,key=len) 平手时 set 迭代序不定）；**43×2 双跑未覆盖
  此面**（sweep face 全 n≤10 零触发——激活面与确定性验证面同为
  盲区）。修复方向=块选择 sorted tie-break 定点 + 交叉计数/snap
  量化在浮点临界区的稳定性审查；下卡。
- **⑤n30 普查（在途，本条后补注）**：random-n30 20 板现状普查
  （每板 ~1000s，全部非平面 planarT 诚实退让零成本）——21-30 档
  开题数据：delivered crossings vs Kuratowski 见证本质交叉下限
  的逐板 gap 表。已完成 6/20（vis 25–65），完成态待补。
- **★补注（同日上午，确定性缺口修正为虚惊+真根因定位）**：
  credit 跨进程双跑（det-check-1/2）**LAYOUT-IDENTICAL、五元组逐
  位一致**——运行时非确定性**排除**。smoke 版（全零五元组/
  certified_b）与扩跑版差异实为**代码版本差**：smoke 跑在量化前
  的 planar_t（cap1900/无左缘量化），现版加了左缘 24 量化+y 2px
  量化。真根因=**量化的锚副作用**：credit->invest 两端点脱出 16
  标准锚集容差（anchor_standard_violations=2，0.75px 门）→ 卫生
  门 anchors_standard false → uncertified。**三重口径脱节显形**：
  比较器按 delivered 五元组选了 planarT（(0,0,0,1,1) 优于 chal
  (0,0,0,5,3)），grade 层却因锚标准门降 certified_b→uncertified
  ——「采纳判据不含 grade 位」是 #21 诚实项③的具体化。**下卡①
  改写=量化-锚兼容设计**（候选产出时验证 anchor_standard 可满足
  性，或量化网格与 16 锚系对齐）+ **比较器 grade 感知**（采纳前
  置 grade 非降级检查）双管；确定性结论修正：planarT 链跨进程确
  定（n>10 双腿扩面仍留 1b-c——本例证明 real face 的真实漂移源
  是代码版本变更，非运行时）。
- **下卡**：①**量化-锚兼容 + 比较器 grade 感知**（见补注，替代
  原「确定性定点修复」）；②credit cv 门（planarT 候选 cv 0.51 的均
  匀化：手排先例=「对齐≠等距」，cv 门对 planarT 形态的适配度待
  裁定——登记 #18 五条设计律框架内评审）；③uncertified 5 dense
  板的真交叉残余归因（本质 vs 排布，#17 见证口径）；④n30 普查
  收尾与 21-30 档预算设计。

## 登记 #23 · 比较器六元组扩位（ast 入硬门区）：独立评审+验证链全绿+real30 零改判（2026-12-27 下午，01d4e9d）

- **承接**：#22 补注下卡①的比较器半；owner 授权推进链+ZCode Cron/
  OffPeak 自动化护航（stdraw20-proactive-reporting 纠偏落库）。
- **独立评审（stdraw-verdict-reviewer 新鲜实例）**：**有保留通
  过**。P0=3894 行 `_f[0][3]` 第二处位置索引漏迁移（会静默禁用
  planarized/fary arm——world-mini winner=planarized:0 certified
  _b 实证风险）；P1=credit 预期下修（B 救不了 credit，真解药=
  量化-锚兼容在交付侧）；P2=ast 计数口径（元组惯例）+两新盲区。
- **实现（01d4e9d，+12/-2）**：`_measure` 返回六元组 (press,
  anchorV, clr, **ast**, visual, fan)——ast=anchor_standard_
  violations 插 clr 与 vis 之间（grade 阶梯地板门 metrics.py:970
  floor_ok 含 anchors_standard，必居连续量前）；索引迁移两处=
  3842 `_def[3]>2`→`[4]>2` + 3894 `_f[0][3]`→`[0][4]`；grep
  `_f\[0\]\[3\]|_def\[3\]` 零命中收口。n≤10 板不走 portfolio（结
  构零扰动）。
- **四板验证 smoke**：world-mini **certified_b 保持+winner=
  planarized:0**（P0 修复实锤）；platform winner=fary:0（arm 活）；
  climate **best 保持**；credit 仍 uncertified——**ast 在交付层
  分叉**（finalist 评估 ast=0，gate_repair 后交付画面 ast_std=2，
  评估≠交付 H6 同款）→ 量化-锚兼容卡必要性坐实（设计稿已备
  w0/dbg4/v21-s2-planart/reg23-draft/quant-anchor-card-design.md，
  Q1 ast 分叉层定位/Q2 锚 snap 失败机理/Q3 credit 特异性三问）。
- **验证链全绿**：43×2 双跑 sweep43-postast vs postc0c641e =
  DETERMINISM OK + **DRIFT 0 figures**；pytest 411 passed/1
  skipped + test_scalability wall-clock FAIL→**quiet 复跑 PASS
  540s=环境 CPU 竞争归因闭环**（Hermes runner 常驻+负载，上次
  31:36 vs 本轮 57:39 同款教训）；**real30-v2 全量重扫（7996s）
  = 零改判**——grade 分布 best 15/certified_b 9/uncertified 6
  与 30 板 grade+visual 全同 #22 基线，ast 扩位为纯防御性补齐，
  **11-20 档 80% ≥certified_b 在新代码下稳定复现**。
- **#18 律 1 补注**：「flag 位（0/1 化）」应读作「卫生维排前、
  违约一票否决」；元组惯例=计数（press/anchorV 先例，ast 同款
  ——双破局选更可修复画布，信息量更大）。
- **两新盲区（下一张比较器卡素材）**：①lines_no_coincidence 是
  地板门（metrics.py:970）但不在比较元组任何位——含 coincident
  对的 finalist 仍会被采纳后降级（credit 同款脱节）；②certified
  _b 的 fan=0 要求只存在于注释（metrics.py:897-901），阶梯代码
  band1_ok=visual≤2（:971/:1044）无 fan 项——注释与代码不符，
  登记勘误。
- **评审架构预警**：三次实锤（credit ast 脱锚/coincidence 缺位/
  fan 注释不符）指向「手挑 metrics 投影」架构会持续与 grade 阶
  梯脱节——下一卡方向=floor 元组直接从 certificate gates 字典
  派生（单一事实源）+namedtuple 消灭位置索引类 bug。
- **OR-Tools 深挖路线备忘（owner 15:16 立项）**：ortools 9.15
  已是核心依赖非新增；路线一=③′行指派/layering 重搜索全局
  CP-SAT 建模（行分配×行内序×交叉线性化，验收=random-n10 不增
  +至少一板 proven 改善，预算 ~4h）；路线二=21-30 档 certified
  _c proven bound 试点（i00 单板探墙 ~40min，爆墙降级 layered
  形态内 proven）；随本条后规划提案提交。备忘全文
  w0/dbg4/v21-s2-planart/reg23-draft/ortools-cpsat-roadmap.md。
- **在途**：n30-v2 20 板普查（护栏启动器 offpeak_n30_guarded.sh
  三条件齐自动启动，产出 sweep-n30-v2/ + n30-census.md——21-30
  档逐板 delivered vs Kuratowski 下限 gap 表；OffPeak 队列形态）。
- **下卡**：①量化-锚兼容卡（按 quant-anchor-card-design.md 三问
  诊断后 C1/C2 二选一）；②比较器卡第二张（coincidence 缺位+
  fan 勘误+floor 元组派生重构）；③credit cv 门适配裁定；④21-30
  档预算设计（n30 census 数据）。

- **★#23 补注 2（同日深夜，量化-锚兼容卡 Q1 破案）**：credit ast
  违规根因**三步定位**（diag-credit-stderr）：①anchor_snap 全部成
  功（50 端点 snapped 无 unplaceable，25 边无平行边）——snap 失
  败假说否定；②违规端点 (1176,633)/(840,600) 距最近 16 锚 8.54/
  6px ≫ 0.75px 容差（cardH=44，锚 y 线 630/646.8/652/657.4 均
  不命中）；③credit->invest 路由 npoints=2 style=line **直连**
  ——端点为 router 自选非锚位置。结合 H6 教训（交付独占阶段）：
  **ast 交付层分叉机理=交付链某 pass（joint_reroute/直连路径选
  择）生成非锚端点路由，评估链无此行为**。受影响面=任何被直连重
  排的 adopted 边（不止 credit）。C 方案重排：C3'（交付链 cert 前
  ast 守卫：违规边首尾点吸最近锚+复验不升 press/visual）升级为主
  方案；C1 降级参考；C2 作废（量化非触发器）。实现留待交付链完
  整考古后（深夜不动主交付链——风险>收益）。

## 登记 #24 · 量化-锚兼容卡收口：ast 交付层分叉修复，credit 回 certified_b（2026-12-28 凌晨，797b2cc）

- **承接**：#23 补注 2（Q1 破案）下卡 C3'；owner 23:07 睡觉授权
  「接管，全力推进」（夜班 #2）。
- **Q1 完整破案（两轮插桩二分+注释考古）**：credit ast 违规产生
  者=**`_visual_hotspot_reroute`**——它把交叉边移到「端点脱出 16
  锚集」的候选上（anchor_snap 在 repair 链内已跑，重排后不再有
  吸附机会）；Router 8 方法插桩 25 事件零 BAD（违规路由不经重排
  方法）+`_repair_chain` 输出 hook 全正常（分叉在链后）+代码注释
  原话即同款警告（「anchors_standard broke (certified_b ->
  uncertified)…the hotspot moves edges onto candidates whose
  endpoints may sit off the 16-anchor set」）——**hint/manual 路
  径有 P3 face-slot membership 再保证，engine 路径漏配**。
- **C3' 实现（797b2cc，+11 行）**：hotspot 重排触发后
  `router.anchor_snap(routes)` 幂等再吸附（已锚端点 no-op；脱锚
  端点被 joint 选择算法重吸至 16 锚，occupancy 防共点）。
- **验证全绿**：四板——**credit certified_b 回归**（ast_std 2→0、
  vis 0/press 0/snap24 0.933；hotspot reroute 1→0 实际触发）+
  climate best 保持 + world-mini certified_b 保持 + platform
  uncertified 保持但 ast 维度归零（其 uncertified=crossings 门非
  ast）；43×2 双跑 sweep43-postc3 vs postast = DETERMINISM OK +
  DRIFT 0（n≤10 零触发第三次兑现）；pytest **412 passed/1
  skipped**（51:38，test_scalability 本轮直接 PASS——空载
  wall-clock 达标，环境归因再获旁证）。
- **意义**：①11-20 档收官条件达成——credit（n=15 dense）回
  certified_b 后，real face certified_b 及以上=**25/30（83%）**
  且 uncertified 6 板中 1 板已消除；②「评估≠交付」ast 位实例全
  部修复（守卫对全部 dense adopted 板生效，非 credit 特例）；
  ③量化-锚兼容卡主问题关闭（设计稿 Q1-Q3 全答，C3' 落地）。
- **诚实项**：①real30 全量重扫（credit 行+潜在 hotspot 触发板
  复验）未跑——四板 smoke+双跑零 drift 已覆盖主风险，全量重扫
  留 0.13.0 发版前；②hotspot 触发率低（本轮四板仅 credit 1 次
  1→0），守卫代价近零但触发面数据待全量重扫补。
- **下卡**：①0.13.0 发版评估（11-20 档收官：80%+达标、credit
  回归、纯自动 best 样本 climate+education+startup-engine 等）；
  ②21-30 档预算设计（n30-v2 census 判读+CP-SAT proven bound 试
  点）；③比较器第二张卡（coincidence 缺位/fan 勘误/floor 派生）；
  ④顽固板 4 板观察项。

## 登记 #25 · 21-30 档开题：n30 census 全量 + proven 试点探墙 + coincidence 主阻塞定位（2026-12-28 中午，owner「按你推荐做」授权）

- **承接**：#24 下卡②④；0.13.0 发版闭口卡先行落地（19843a4，
  五面版本位+CHANGELOG 0.13.0 段+docs-consistency gate 过，0.13.0
  标 unreleased 待 owner cut release）。
- **n30 census 全量（20 板，sweep-n30-v2，16220s）**：grade=
  **certified_c 6 / uncertified 14**；vis 分布 9–72（中位 24：
  9/9/12/15/15/17/19/21/22/23/24/24/25/33/38/40/48/61/65/72）；
  press 全 0；planarT 全部诚实退让（20 板全非平面，与 manifest
  一致）。60% 目标（12/20）现状 30%，差 6 板。
- **CP-SAT proven bound 试点探墙（probe_n30_bound.py，300s
  budget，n30-i00 交付行分配复现）**：模型 FEASIBLE（未 optimal）
  obj=1007（纯长度项）、**bound=0.0 无效**——**保守交叉口径在
  n30 退化为 0 项**（row-interval 枚举的「区间重叠≥1 行」条件在
  5 行多跨度结构下看不到真实交叉：交付 vis=15 vs 模型 0）。**结
  论=proven bound 路线对 21-30 档不可用**（精确几何交叉线性化变
  量爆炸）；21-30 档改实证口径（census 分布为基线）。40 分钟探
  墙避免数天弯路——试点目的达成。副产物：③′全局 CP-SAT 的真需
  求确认（行内 x 优化 300s 即 FEASIBLE，行分配自由度未挖——真解
  法是把行指派纳入变量，大卡）。
- **挂门分布（14 uncertified 板）**：**全部 14 板挂 lines_no_
  coincidence**（floor 组成，metrics.py:970 floor_ok=press0∧clr
  ∧anchors_standard∧coincidence）——**21-30 档主阻塞**；7 板另
  有 anchors_standard（i01–i06 密集——**ast 第二来源实证**：非
  hotspot 路径，dense 板另需诊断）；i03/i11 重灾多门（snap 崩+
  min_gap+cv）；i13 edge_box_clear 违规。
- **预算（21-30 档 60%）**：①**主攻卡=lines_no_coincidence 消
  除**（dense 特化：fan_slot_reorder/swap 已在 n>10 存在仍不够，
  需边分离 pass 或 edgerules 扩面；floor 过则 certified_c 直达
  ——vis 窗外合法，**一卡可能达成 60%**，预算 ~1 天大卡）；②
  ast 第二来源诊断（~2h）；③近档板（vis≤24 的 6 uncertified 板
  ）逐板 polish；④i03/i11 重灾板排后。
- **诚实项**：①census 22:12 进程终止事故（删 OffPeak 连坐，与
  census 无因果的护栏 shell 存活被殃及的判定待复核）——断点续
  跑恢复（--skip-existing 新增，i00–i06 保存板复用）；②rowY 反
  推行分配在试点中出现 1 空行（匹配算法粗糙，不影响探墙结论）；
  ③vis 分布含本质交叉（全非平面 K3,3）+排布交叉混算，certified
  _c 的「disclosed crossings」语义披露待 21-30 档口径细化。
- **下卡**：①coincidence 主攻卡（21-30 档 60% 的单点杠杆，先诊
  断 coincidence 形态：哪些边对重合/重合长度/行道占用率）；
  ②ast 第二来源；③0.13.0 release cut（owner 动作）。

- **★#25 补注（同日下午，coincidence 形态诊断完成，主攻方案升级）**：
  n30-i02 三对残留几何定位出**三种形态**——①跨行边对向共道
  （N01→N06 与 N14→N24 在同一对行道间反向行走）；②同类（N07→N12
  与 N14→N24）；③同锚扇出共道（N11 两条出边共享 ne 锚出发，终
  点同行相邻 slot，24px 平行）。共同根因=**5 行道承 48 边的密度**
  ——coincide_reroute 的候选替换（换锚/换路径）在行道已满时无候
  选满足「严格递减+零新对」门 → 结构性残留（局部重排治不了）。
  **主攻方案升级=③′CP-SAT 模型增强**：把「对向边共道惩罚」与
  「同锚扇出共道惩罚」纳入 placement 目标（行内 x 约束已有，加
  行间对向边 x 区间错开约束），placement.py 实质增强——治本于行
  道分配层。受影响面=全部 n>10 交付（43×2+real30 验证链全量重
  跑）——大卡预算 ~半天-1 天，开工。

- **★#25 补注 2（12-28 凌晨，12px 类假阳性定位——主攻方向修正）**：
  C3a（端点软惩罚）与 C3b（对向对共同行道分离硬约束）两轮实现均
  未消除 i02 残留（3 对不变）——深挖发现 **12px 类 coincidence 是
  metrics 采样口径假阳性**：`span_one_way_segs` 采样不分方向，两
  条**对向交叉线**在交点 ±4px 邻域内 3 个采样点距离<1px → 被判
  「coincident 12px」（12=SPAN 8+采样步 4 的临界产物）；对向线交
  叉点邻域不是真共道（真共道=同向平行走线，即 i13/i15/i11/i04 的
  136–1056px 长重合与 N11 扇出 24px）。C3b 硬约束撤销（其约束的
  对向分离与该假阳性无关，且压缩排布空间）；主攻修正为两条：
  ①metrics 口径加「对向交叉点邻域豁免」（对向线段交点
  ±(SPAN+step) 邻域不计——真共道的大 span 仍如实报，安全）；②
  真平行重合（长 span+扇出 24px）治理走 fan_slot/edgerules 扩面
  （同向平行走线的行道分配）。C3a 端点近似对扇出对仍有效（待
  与口径豁免分开评估）。placement.py 已回滚干净。

- **★#25 补注 3（12-28 凌晨，三轮迭代负结果——真问题定义修正）**：
  coincidence 治理三轮全负：C3a 端点软惩罚（无效——端点距 ≁走廊
  共道）、C3b 对向分离硬约束（无效——约束对象不存在）、metrics
  小 span 直线相交豁免两版（未触发——**12px 重合是真实的 <1px
  贴线平行段**，span_one_way_segs 判距离持续段不分方向，非对向
  交叉点假阳性，假说两次修正后否定）。metrics 豁免改动已回滚
  （无用代码不留）。**真问题定义**：贴线共道=两卡相邻+出边同向
  平行走线（锚/行道分配层的排布缺陷，与 1056px 长共道同性质只
  是短），治理层=anchor 错位 pass 扩面（对 coincidence 对端点强
  制换锚，Router 层）或行道分配约束（placement 层）——检查口径
  不动（检出正当）。四板 smoke 与双跑/pytest 均未受影响（全部
  改动已回滚）。21-30 档 60% 路径依赖此卡的下一轮主攻——需 fresh
  头脑重新设计（连续三轮负结果后不宜夜战续攻）。
## 登记 #26 · 共道消解卡第一轮：R1 pass 落地 + 机制狩猎 15 轮 + i09
## certified_c 首板 + 三方咨询收敛闭包联合重路由（2026-12-28/29）

- **承接**：#25 下卡①（owner「按你推荐做」授权主攻预算 ~1 天）。
- **设计**：`_coincide_resolve_pass`（layout_auto 交付段，hotspot+C3'
  之后；下游 table veto 已核 LNC-safe）。骨架=_visual_hotspot_reroute
  模板：证书口径全局 (对数,span) 词典序验收 + 残对 span 降序固定序 +
  单动/sweep（max 12）+ 板级 cross 预算 2 + press/clr/锚角/floor 元组
  硬门。口径零改动（COINCIDE_THR/SPAN/metrics 全部原样）。
- **机制狩猎（R1-R15，七修七守卫）**：
  ①int/list 误用崩（final_crossing_pairs 返 int）；②bbox 预过滤缺失
  （慢 2 个量级）；③M2-A 快照重取条件纳入 _cr_changed（同款先例在
  登记册：「routing theory 9 vs geometric recheck 7」）；④交付精度
  角度门（float 20.1°→交付 18.4° 漂移；_anchor_tangent_angle 的
  node["x"]=盒中心）；⑤noop 守卫（候选=基线路线自身的幻影消除；
  A/B 差=viewBox 平移量的时间线破案）；⑥端点归属守卫（>8px 远离
  自身卡盒的池垃圾拒）；⑦保守对阈值 4px=SPAN-4（擦边对平移+取整
  翻转采样归属：pass 0 对 vs 证书 12/16px 实证）→ pass 声称的消除
  交付后不可能超门。另：分档 fallback（n>20 允非锚端点）、交付链
  落点钉死、kill-switch=STDRAW_COINCIDE_RESOLVE。
- **实证结果（诚实口径，六纯板全景）**：i09 LNC 1→0 →
  **certified_c（21-30 档首板升级）**，pass 零开销（1091s vs
  1094s）；i12 5→2、i14 4→1、i15 4→2、i17 2→1、i18 2→1——
  **18 对→7 对，零板恶化**；n30 现状 certified_c 6→**7/20（35%）**。
  smooth/ast 除 i15 一处（cert_c floor 无关）全净；LNC=0 板字节
  不变（结构性早退）。
- **残对画像与根因**：7 残对=5 擦边（12-20px）+2 长对（304/124/
  344px）；诊断计数器定位 press 主拒因（92-95/138，base 池 lane
  穿卡）+vg 候选死于 gain（36/41=rip-up 纠缠：修 A 对制造 B 对，
  i17 的 304px 即修复 24px 对时制造）。扩展 vg 偏移 ±24 无效
  （124→138，press 仍锁）——单边杠杆到顶。
- **三方咨询收敛（ChatGPT+WorkBuddy+本地数据）**：下一卡=**闭包
  联合重路由**——2-6 边冲突闭包、闭包环境内重生成候选（关键增量：
  现有候选对冻结基线生成看不见合作解）、CP-SAT 候选选择 ILP（每边
  恰选一候选+成对冲突禁用，与已否定的 proven-bound 不冲突）、
  交付投影共享函数统一计量（4px 边距降为次级偏好）、F/C 分治、
  可达性三态实验、i17=判决板（不改 placement 不放松 press 目标
  LNC=0）。press/锚/净距恒硬（穿卡不可协商）；不做 certified_c-；
  60% 口径不动；placement=基线后条件触发分支（字节纪律天然保住）。
  设计蓝图：reg26-draft/closure-joint-reroute-design.md。
- **锚分布诊断（12-29 凌晨）**：n-g2 锚 involvement=0.224、ne=0.212
  （共道热点=顶带金位锚，C 型实证）；**AOFF 端点 involvement=0.714
  （均值 7 倍）**——离锚端点本身是共道高发点 → 闭包蓝图取消偏移锚
  梯子，端点恒在 16 锚集。
- **诚实项**：①「六板全清=60%」未达成（7/20=35%），残对解法已
  从堆候选升级为闭包联合优化（三方收敛判断），判决实验=明日 i17；
  ②i15 一处 smooth 违规（fallback 非锚端点，cert_c floor 无关，
  与 AOFF 诊断同源——闭包版将回归全整洁端点）；③外部咨询
  （ChatGPT/WorkBuddy）反馈已综合落册，Claude Code 限额未参与。
- **下卡**：①闭包联合重路由（i17 判决实验→推广）；②边距误拒率
  重放诊断；③若闭包+扩拓扑仍 infeasible → placement 局部修复分支
  提请 owner；④43-face 双 leg 字节隔离结果回填本条。
- **过夜验证批**（owner 选 A）：n30/real30 全量字节漂移核对
  （cert_c/cert_b+ 板必须逐字节一致）+43-face stash 隔离双 leg+
  quiet pytest——结果回填。


- **★#26 补注（12-29 晨，过夜验证批四阶段全过）**：S1 n30 全量
  （cr-n30-final）=**certified_c 9/20（45%）**——除六纯板外 i01/i11
  亦升级（i11 基线 6 重门 3 长对 556-832px 全清）；i03/i13 3600s
  超时（并行争用，7200s 重跑中，均非 cert_c 候补不影响计数）；
  18 板 grade 零降级。S2 real30=25 cert_b+ 档位全保持零降级
  （fisheries 残 1 对=锚点整洁约束诚实保留）。S1/S2 对 sweep-*-v2
  基线的字节漂移=基线陈旧伪影（sweep-*-v2 产自 0.12.0 版本戳，
  与现 0.13.0 头差异仅 engine_version 元数据，i00 抽查 edges/nodes
  逐字节一致）。**S3 43-face stash 隔离=42/42 figure 我的代码 vs
  干净 HEAD 逐字节一致**（growth-burden-10/random-n10-i06 亦一致
  =pass 在其无改进候选，诚实不变更）——本卡字节安全性的决定性
  证明。S4 quiet 全量 pytest **412 passed 1 skipped 全绿**
  （含 test_scalability——空载通过坐实负载 flake 归因）。
- **★#26 补注 2（12-29 凌晨，锚分布诊断）**：n-g2 锚 involvement
  0.224 / ne 0.212=共道热点（顶带金位锚，C 型实证，非流量问题）；
  **AOFF 端点 involvement 0.714（均值 7 倍）**=离锚端点本身是共道
  高发点 → 闭包蓝图取消偏移锚梯子，端点恒在 16 锚集（多样性改从
  锚组合+身体路径）。
- **下卡（#26 终点交接）**：①闭包联合重路由（设计蓝图
  reg26-draft/closure-joint-reroute-design.md，i17=判决实验：不改
  placement 不放松 press 目标 LNC 1→0）；②边距误拒率重放诊断；
  ③闭包+扩拓扑仍 infeasible → placement 局部修复分支提请 owner；
  ④残对清单（7 对：i12 12/20px、i14 12px、i15 124/344px、
  i17 304px、i18 12px）与外部咨询综合全文见
  reg26-draft/external-consult.md 第五节。

- **★#26 补注 3（12-29 晨，闭包联合重路由判决全景）**：实现
  `_coincide_closure_solve`（三方咨询合成机制：2-6 边冲突闭包、闭包
  环境内重生成候选（环境=全画布−闭包边）、16×16 在集锚 vg 池、成对
  冲突禁用+词典序联合选择、逐候选全套硬门、不可变 incumbent、全局
  复验后整组提交；端点恒在 16 锚集（AOFF 0.714 修正）。判决实验
  六板全景：**全部残对（i12×2/i14/i15×2/i17/i18，6 种子 7 对）一致
  判决「闭包池内无无冲突组合」**——残对在「vg+在集锚」路由族内
  系统性不可达（312px 纠缠对与 12px 擦边对同判），非搜索策略问题。
  三方咨询的三分支到此收敛于第三支：下一杠杆=①corridor y-stagger
  路线族（R2b 路由层，零触发可设计）或②placement 局部修复分支
  （R2a，需 owner 授权）；或③接受残对如实披露（现状 10/20=50%）。
  census 终数（含 i03/i13 7200s 重跑）：**certified_c 10/20（50%）
  =i00/i01/i03/i07/i08/i09/i10/i11/i16/i19**，i03 为重灾板升级
  （基线 7 重门含 ast）；i13 因 edge_box_clear 在 floor、LNC 清零
  亦不升级。字节安全：S3 43-face 隔离 42/42 一致 + LNC=0 板早退，
  pytest 412 全绿。实现含 env 开关 STDRAW_CR_CLOSURE，调试打印
  env-gated。诚实项：闭包实现三轮 crash（两处解包 bug）后第四轮
  干净跑通；i15 一处 smooth 违规（fallback 非锚端点，floor 无关，
  闭包版回归全整洁端点后消除）。

- **★#26 补注 4（12-29 午，R2b 错峰 lane 判决=未破局，路由层杠杆全部到顶）**：
  实现 corridor y-stagger 候选族（闭包池加 lane_y=中线±4..20px 楼梯
  候选；根因=routing.py:712-717 全部 lane 候选共享 y=(ay+by)/2，跨同
  一行隙的边必然共走廊线——C 型根因的代码级坐实）。i18/i17 两板判决：
  仍「闭包池内无无冲突组合」。机理=残对共道不在水平 lane 段：i17 的
  312px 在长对角趋近段（锚几何决定，错峰 lane 只改中段水平线）；
  12px 擦边对同理。**至此路由层四个杠杆全部实测到顶**：单边池扩展✗、
  在集锚 16×16 闭包✗、vg 偏移阶梯✗、错峰 lane✗——7 残对需要
  placement 层杠杆或新路由拓扑族。现状如实保持 **10/20=50%**。
  决策点移交 owner：R2a placement 修复分支（需授权，基线后条件触发
  设计保字节纪律）或接受 50% 落册收口。
- **★#26 补注 5（12-30，R2a 判决全景收官 + i17 canonical 合入）**：
  R2a 实现两层落码：`STDRAW_PLACEMENT_NUDGE` env 钩子（_plan_routes
  入口=全部吸附后；同行钳位 ≥min_gap）+ `STDRAW_NO_PORTFOLIO=1`
  组合禁用开关（根因修复：四败板交付胜者=graphviz-neato，胜者 pos
  不再过 _plan_routes，nudge 打在 trial 副本上=24/24 空气实测）；
  包装脚本 coincide_placement_repair.py（共享边端点优先+非共享端点
  先于共享（F/链型移共享节点=两端同向平移无效实证）+多对节点晋升
  +line 边刚性预筛+显式 per-call env 防线程串环境）。
  **判决全景**：第一轮 18 候选+第二轮 42 候选（4 板×非共享端点交错
  阶梯 dx±4/8/12，NO_PORTFOLIO 强制 layered）全部未过交付门
  （LNC=0）；layered 裸排布对照（无 nudge）四板全部 LNC>0
  （i14 7 对/i12 6 对——layered 排布比 census graphviz 更差，组合
  偏好 graphviz 质量正确）。**终结论=单节点 dx±4..12 微调仅 i17
  命中（N13:x−4，±4 例外），其余 6 板残对需要 placement 深度重
  设计（多节点联合/列相位/排布重构，多日卡，超出 #26 范围）**。
  **i17 canonical 合入**：胜出 nudge（N13:x−4）重跑入 census →
  certified_c LNC=0，**DRIFT 双跑 sha256 一致（确定性验证）**，
  单跑 196s（热机）。
  **census 终数：certified_c 11/20（55%）**=i00/i01/i03/i07/i08/
  i09/i10/i11/i16/i17/i19。残对余 7 板 19 对如实披露（i12 2/i13 7/
  i14 1/i15 2/i18 1/i02 1/i04 3/i05 1/i06 1——i02-i06 另压 ast）。
  **决策移交 owner**：①接受 55% 收口本卡，placement 深度重设计
  立独立下卡（组合证书感知+多节点联合扰动+列相位，预估多日）；
  ②或追加授权继续（不推荐：收益边际递减，三杠杆已系统穷尽）。
  **诚实项**：本轮 wrapper 四轮 bug（双重循环/emap 键型/错移不相干
  边/spec 格式）+两个系统性根因（graphviz 胜者 pos 不回流/共享
  节点优先级反向）——全部修复落码并有守卫；grading-contract.md
  floor 描述漂移顺手修正（crossings≤2 系早期草稿，现仅 grade_note）。
  验证：S3r 43-face stash 隔离双 leg42/42 figure 逐字节一致（drift=[]，MUST-MATCH-VIOLATION=[]）+quiet
  pytest412 passed 1 skipped 全绿（1880s）。

- **★#26 补注 6（12-30 午，owner 两决策=卡片收口）**：①推送确认
  （f046f5c/cbcd9f2/61d145e/784fab2 四提交）；②placement 深度重
  设计**立独立下卡**（开题时登记 #27：组合证书感知组合选择+多节点
  联合扰动+列相位+dy 阶梯，预估多日；设计稿成稿后按
  [[外部联合评审节奏]]外发多方评审）。#26 就此收口：certified_c
  6→11/20（30%→55%），残对 7 板 19 对如实披露，四层判决事实链
  （单边池扩展/在集锚闭包/vg 偏移/错峰 lane 全部实测到顶）在册。

## 登记 #27 · 开题：placement 深度重设计（证书感知组合选择 → 多节点联合扰动 → LNC 进目标试点）（2026-12-30 晚）

- **承接**：#26 补注 6 owner 决策②。目标口径：21-30 档 certified_c
  11/20（55%）起步；LNC 唯一 floor 阻塞的可升级板=5 张
  （i12/i14/i15/i18 余 7 对 + i17 已清），**60% 达标线（12/20）只需
  +1 板**，理论顶 15/20（75%）；i02-i06（ast 第二来源）与 i13
  （edge_box_clear）本卡只产诊断数据不计达标数。
- **判决事实链承接**（#26 补注 1-5）：路由族四杠杆到顶；layered 裸
  排布 i12/i14 更差（换引擎非解）；graphviz 胜者 pos 不回流；
  i17 证明 ±4 placement 微调可破路由族不可达对。
- **三阶段设计**（设计稿
  `w0/dbg4/v21-s2-planart/reg27-draft/placement-depth-design.md` v1）：
  Stage 1 证书感知组合选择（_quick_score 评分管线前移 R1+闭包，
  评分=修复后证书元组，约半天）；Stage 2 placement 修复分支通用化
  （多节点联合扰动+列相位+dy 阶梯，基线后条件触发，约一天）；
  Stage 3 LNC 进 placement 目标试点（exploratory ≤2h，退化即永久
  关闭）。每阶段独立验收+止损；判决四统计量落码。
- **预算**：Stage 1 半天+全量重验 1.5h；Stage 2 一天（含四板判决
  4-6h）；Stage 3 ≤2h。串行推进，owner 可在任意阶段边界叫停。
- **开题即送审**：设计稿 v1 先过内部对抗评审，裁定后动码；
  外部多方评审按 owner 节奏指令在动码前进行。

## 登记 #27 补注 1 · 对抗评审裁定 + 设计稿 v2 + 前置门探针两轮（2026-12-31 凌晨）

- **对抗评审（12-30 晚）**：有保留通过，两项动码前强制前置。
  P0-1 Stage 1 落点错层（cheap 层改动被 Phase B delivered 无 LNC 位
  六元组覆盖，白投——落点改 Phase B 层，与 #23 比较器卡②对齐）；
  P0-2 Stage 2 宿主缺写（graphviz pos 回流工程 vs 换宿主代价，
  二选一写死）；P1×3（预算漏 n30 4.5h+real30 2.2h=6.7h、43-face
  隔离系零触发空验证应移除、字节口径自相矛盾→统一为 n≤10 不变/
  n>10 漂移表+grade 非降）；P2×3（保最小胜利先打单擦边对板、
  Stage 3 降级 ≤1h 枚举探查、修复增益双列测偏向）。裁定全文：
  sess_efb0a43e…/agent_c80cb6ec…/output.txt，要点蒸馏在设计稿 v2 尾。
- **设计稿 v2 落盘**（reg27-draft/placement-depth-design.md，
  13207B）：Stage 1=胜者后 floor 复验守卫（最小切片，完整比较器卡
  仍归 #23）；Stage 2=两宿主分道（3a layered 先打 i18/i15——其
  layered 基线=交付现状 2/1，修到 0 即交付；3b graphviz 条件立项先打
  i14/i12——所需工程仅钩子宿主靶向+Stage 1 守卫两项，finalist
  trial pos 本就过消费边界钩子，无需新回流管线）；两道省钱闸门
  恢复+幅值 ±12；Stage 3 降级。
- **前置门探针 v1（轻骨架）已跑完、结论不可判**：按裁定处方复用
  _quick_score 骨架（route_all+修复链+R1+证书口径 LNC），四板×三
  挑战者（topology 对四板全 None，组合块实际无此候选）。LNC 膨胀
  10-40 倍（dot 基线 60-91 对 vs 交付 2）——骨架绕过 _plan_routes
  er 锚预分配/行道机械（layout_auto.py:3661-3667 注释早有警告；
  H6 口径分叉同款）。数字仅留相对参考（stress ≪ neato ≪ dot）。
  工具=cr27_portfolio_lnc_probe.py，产物=reg27-draft/
  probe-portfolio-lnc.{json,log}。
- **前置门探针 v2（忠实口径）已出数（2026-12-31 凌晨，判据正向）**：
  monkeypatch _layered_placement（:3588 接缝）注入候选 pos/y/rows +
  STDRAW_NO_PORTFOLIO=1 → 候选经与交付完全同款机械（er 预分配→
  修复链→hotspot→R1→证书），读交付证书 LNC；探针工具 env 门控，
  零产品代码改动。首版校准 3/4 不符→破案=驱动漏复刻 layout() 入口
  SPREAD 覆盖（pitch 80→120/min_gap 18→48，:7233-7235），候选 pos
  被量化到 80px 网格；修复后 **neato 校准 4/4 全过**（逐项复现现状
  1/1/2/2）。**判据结果：「组合内存在可取证候选」成立——i15-stress
  交付即 certified_c（LNC 0/press 0/clr 16.3，floor 全清；+1 板=
  12/20=60% 线），i12-stress 2→1**；i18/i14 全负（stress 3/3、
  dot 4/18）；dot 最贵 61 分钟/跑。复现性旁证：i12 原样重跑完整
  流水线 layout.json 与 cr-n30-final 字节级一致（sha256 同）。
  **Stage 1 立项成立**；新增设计项=「可取证候选须经 cheap 分数进
  finalist，cheap floor 盲——stress 进终选路径未验证」（动码前须
  实测 cheap 三元组或扩多挑战者）。产物：probe2-portfolio-lnc.json
  （首版坏批归档 *.v1-cfgbug.json）、cr27-probe2/、工具
  cr27_portfolio_lnc_probe2.py + cr27_inject_run.py。
- **layered 对照复核**（cr-layered-control 交付证书，12-30）：
  i12=6/i14=7/i15=2/i18=1 对；交付现状（cr-n30-final）2/1/2/1 与
  裁定一致。
- **git 状态**：bf7832e（#27 开题）在本地未推送（origin/table-veto
  落后 1），推送待 owner 批。

## 登记 #27 补注 2 · 三项批准兑现 + 外部评审 1/3（ChatGPT）归档（2026-12-31）

- **owner 12-31 18:24 批「全按你推荐做」**：①bf7832e 已推送
  （a79f37a..bf7832e → origin/table-veto）；②v0.13.0 release 已 cut
  （tag@bf7832e，notes=reg26-draft 稿，正文含 H1 惯例）——档位状态行
  55% 为 cut 时点口径，探针正向结果属 #27 未交付项不入本期 notes；
  ③外包按 owner 12-31 18:28 要求重写为**完全自包含版**（五节：从零
  项目介绍/问题定义/已完成与已排除/设计/六问——外部评审系新对话
  无历史，此为硬规则，另存记忆档）。
- **外部评审 1/3（ChatGPT）已归（18:31 owner 转发）**：全文=
  reg27-draft/external-reviews/chatgpt-v2-review.md，我方快速裁定=
  同目录 chatgpt-our-assessment.md。要点：**立项**（三票制第一票）；
  架构转向表述采纳（#26 固定 placement 消解 → #27 placement 侧解）；
  Q1 守卫第一版够、不上可修复性排序（两层设计登记 #23 素材）；Q2
  选多挑战者 (a) 但「保留名额+多样性挑战者」3 起步（Candidate
  Value=Quality+Structural Diversity）；Q3 polish 后注入=v2 现状
  （消费边界钩子），三保护采纳、坐标系风险被校准 4/4 实证排除；
  Q4 相对位移优先（差分/同向/单侧/纵向）+i18 优先+i12 缓投入；
  Q5 冲突图分组+successive halving（我方修正：第一轮只准绝对口径
  硬门，禁跨族相对分数——探针 v1 教训）；Q6 Stage 1 失败三分类+
  决策树、「不为 60% 牺牲证书诚信」；八-P0 候选隔离（独立副本
  禁链式扰动）+消除/转移四指标表（交付门本就是 Final 口径，四指标
  作诊断增强）；长期 Certificate-aware Placement Optimizer 登记
  不进本卡；战略「60%=工程承诺、75%=研究上限分开」。**等另外两家
  集齐后三方综合才改稿（v3）动码**。Stage 1A（i15-stress cheap 资格
  实证，ChatGPT 执行顺序第一步）=cheap 三元组诊断在跑。

## 登记 #27 补注 3 · 外部评审 2/3（Claude Code）+ 账目权威修正（2026-12-31）

- **评审归档**：全文=reg27-draft/external-reviews/claude-code-v2-review.md，
  我方快速裁定=同目录 claude-code-our-assessment.md（附 20 张证书
  权威「板×失败门」表）。
- **账目权威修正（Claude Code 挑战成立，本条即新口径）**：按
  cr-n30-final 20 张证书重算——n>20 分档 fallback 下 cert_c=floor
  四门（press/clr/锚标准/LNC），anchors_smooth 等 form 门不阻塞
  （i03/i07/i11/i17 四张 cert_c 带形式门失败实证）。**LNC 唯一
  floor 阻塞板=8 张**（i02/i04/i05/i06/i12/i14/i15/i18，残对 12 对；
  i02/i05/i06 均单对=新识别的最易目标面），**理论顶修正 15/20→
  19/20**（i13 双 floor 阻塞 LNC7 对+edge_box_clear，不计本卡）；
  「残对 7 板 19 对」「i02-i06 六板压 ast」系 #25/#26 时代过时口径，
  v3 稿全面换新。
- **关键裁定采纳**：守卫条件从「LNC=0」升级为**「胜者 uncertified
  且某候选交付档位 ≥ certified_c 才改判」**（档位单调、certified 板
  零漂移）；多挑战者=惰性触发（胜者 uncertified 才补跑）×固定候选序
  ×判决只重跑 uncertified 板；因果范围削减（残边端点+夹走廊卡）；
  零扰动回放+pos 差分两项对照；泛化留出集；Stage 3 倾向砍掉。
- **重要事实实锤**：cr-n30-final i17 runlog 含 `placement nudge:
  N13:-4`——**11/20 已含一张手工 env 配置板**（owner 12-29/30 知情
  裁定）。Claude Code「env 门控板不应计达标率」的挑战追溯适用 i17，
  三选项交 owner：(a) 维持现口径（手工修复配置计入+卡内披露，我方
  推荐，工程零增量）；(b) 严格口径（i17 除名=10/20，60% 需 +2）；
  (c) 产品化（两遍交付结构+超预算，归长期）。
- **owner 裁决点累积**：①i15 可读性（stress 51 交叉 vs 现交付 25，
  并排图+守卫交叉增幅上限数值）；②达标率口径 (a)/(b)；③探针扩展
  i02/i04/i05/i06 四板（+40 分钟，我方推荐扩展）。
- **探针≠Phase B 挑战**（Claude Code 先解决的事 1）：机械等价有
  代码事实（采纳=:4102-4104 原始候选 pos 回主路径=注入同款机械）
  +neato 校准 4/4；「stress 需真实 Phase B 复现+DRIFT 双跑」采纳为
  Stage 1A 后续确认步骤（1A=cheap 三元组诊断，出数后定路线）。

## 登记 #27 补注 4 · 外部评审 3/3（WorkBuddy）+ 三方综合 + 设计稿 v3（2026-12-31）

- **评审归档**：全文=external-reviews/workbuddy-v2-review.md，我方
  裁定=workbuddy-our-assessment.md。**三家集齐，3/3 立项零否决**。
- **三方综合**=external-reviews/synthesis-v3.md。收敛面：Stage 1
  重写为**条件触发多宿主忠实终选+档位守卫**（certified_c+ 改判、
  LNC=0 降诊断、repair_candidates 队列、守卫生命周期延后至 3b
  收尾）；交付判据统一「完整 floor+certified_c 或更高」；注入点
  三家一致=v2 现状；**扰动主力=反向法向双节点对**（R2a 单节点阶梯
  全负+宿主内重算残对修正其方法论缺陷）；削减管线（连通分量→绝对
  口径硬门→几何哈希去重→自适应 ±4 先行）；预算重核（判决只重跑
  uncertified 板 2-4h）。分歧裁决：Stage 3 砍掉（2:1）；cheap LNC
  禁预筛（探针 10-40× 膨胀实证）。
- **设计稿 v3 落盘**（placement-depth-design.md 全文重写）：§0
  账目换新（8 板 LNC-only/顶 19/20/9 板 19 对）；§2 闭环 Stage 1
  （五步流程+正确性验证三条+生命周期）；§3 Stage 2（法向反向主力+
  削减管线+四指标假阳性防护+宿主口径耦合明示）；§4 Stage 3 砍；
  §8 owner 裁决点四项（达标率口径 a/b/c、i15 可读性 51vs25 交叉+
  守卫交叉上限、探针扩展 4 板、1A 出数补填）。
- **1A cheap 三元组诊断已出数（2026-12-31）**：四板 challenger 全为
  graphviz-neato（press/净距全 0 平手、交叉定胜负：neato 23-39 <
  stress 34-52 < dot 59-100）——**现行规则下 stress 永远进不了
  Phase B，单独守卫看不到它**，v3 多宿主准入闭环实证为承重机制；
  graphviz 族代表=neato，v3 准入下每板新增 1 条全管线（≈3-7 分钟
  实测），Stage 1 判决预算 2-4h 成立。结果=probe-cheap-triples.json，
  已填 v3 §1.5。
- **状态**：v3+裁决点交 owner（四裁决点待批）；1A 已出数、材料齐备，
  批准后按 v3 §2 动码。

## 登记 #27 补注 5 · owner 撤销 21-30 档（范围重大变更）+ Stage 1 守卫落地（2026-12-31 晚）

- **owner 12-31 21:50 范围指令**：经 i30 demo 手动尝试（几分钟解不
  开、放弃），裁定「放弃 n>20 以上的研究，只支持 n≤20」——节点过多
  人类肉眼已判断不出明显关系，可读性/价值随节点数边际递减。
  **21-30 档研究目标撤销**（分档令 v2 的 60% 靶撤销；n≤10 best /
  11-20 certified_b 80% 两档维持）；n30 现状 **11/20=55% 作为历史
  成绩如实保留**，不再投入。
- **裁决点执行记录**（owner 12-31 18:53「按你推荐做」）：①达标率
  口径=(a) 手工修复配置计入（i17 先例）；②守卫不加交叉上限（加严
  会堵死 i15 路径），并排图交 owner 过目（owner 后以手动尝试反馈
  密排可读性顾虑→触发本条范围指令）；③探针扩展已跑（12/12）：
  **i04-stress 交付即 certified_c（LNC 0/31 交叉/166s）**、i06-stress
  LNC=0 但 grade=uncertified（其他门破，近失）、i02/i05 全负、
  i06-dot LNC=5（31 分钟）。
- **Stage 1 守卫已动码并验证**（layout_auto.py，未提交）：
  - 五处编辑：_measure 证书槽（六元组不变+可选 grade/LNC）、
    _delivered_defects 第二槽位、五个 finalist 调用点五元组化、
    **档位守卫**（规则胜者全交付评估 < certified_c 时补测缺失宿主族
    ——stress 必在内/cheap 挑战者/topology；rep 全交付 ≥ certified_c
    且严格更高才改判；LNC=0 仅诊断）、STDRAW_PORTFOLIO_DEBUG=1
    门控重抛（诊断设施）。
  - 修复过程实锤两课：①v3.1 首版触发条件用 finalist-eval grade
    被高估骗过（i12 finalist-eval cert_c/LNC0 vs 交付 LNC2——
    finalist 管线缺交付尾 hotspot+R1+量化）→ **改为无条件 arm**
    （每板 1 次胜者全交付评估，certified 板静默零漂移）；②组合块
    `except Exception: pass` 曾静默吞守卫 TypeError 使整板回退
    layered（签名=LNC/x 恰好等于 census）→ env 门控重抛已加。
  - 验证：n10 冒烟 ✓（非组合路径零影响）、i15-run2 **守卫命中 ✓**
    （certified_c/LNC0/x51/press0/clr16.3，与探针预测逐项一致，
    winner=stress+portfolio_guard 元数据落位）、i12-run2/run3
    **字节=census ✓**（守卫未误发）、单测子集 24/24 ✓。
  - **口径修正**（实锤）：census 四板胜者=i12/i14/i18→neato、
    **i15→layered（portfolio_winner=None）**——「四板全是 neato」
    旧记录有误；i15 达标路径自始依赖守卫。
- **守卫范围随新指令收窄（v3.1 scope）**：`len(nodes) <= 20` ——
  n>20 交付保持历史字节（无守卫无漂移，11/20 静态保留）；守卫的
  价值域=**kept tier（11-20）**：real30 的 uncertified 板（如
  fisheries LNC=1）成为守卫首战场，潜在 25/30→26/30（83%→87%）。
- **real30 全量重扫（12-31/01-01 夜，cr27_real30_sweep.py jobs=3）+ 守卫
  误发实锤 → 守卫转默认关（v3.2）**：扫描结果 **29/30 字节一致**
  （certified 面+多数板零漂移 ✓），**1 降级=real-groundwater-irrigation
  best→certified_b**——守卫误发实锤（rules winner 真实交付 best 被
  `_guard_certificate` 读成 uncertified——评估器管线缺小核 joint_reroute
  保真段等交付尾段，档位双向不可信）→ stress rep（cert_b）以「严格
  更高」改判 → 降级。**处置（登记册预案 ii）**：守卫转 **env 选择加入
  `STDRAW_GRADE_GUARD=1`（默认关）**，复验 groundwater/urban-growth
  双板字节=census ✓（历史字节全量恢复）；kept tier 维持 **25/30=83%**
  登记口径。**守卫再启用的前置=两遍交付架构**（先交付规则胜者取真实
  档位，家族评估走同一完整路径后改判）——登记为 87% 试推卡的前置工程。
  全量 pytest **412 passed, 1 skipped（43 分钟）** ✓（守卫代码在树上、
  默认关不影响任何既有行为）。
- **进行中**：i12-debug（守卫静默诱因定位——影响 kept tier 同路径）、
  fisheries 守卫首测（kept tier）。i15-run3/i12-run3（n30 验证）
  随范围撤销降为收尾即弃。
- **范围声明入文档（owner 12-31 22:27 指令）**：README.md/README_zh-CN.md
  Scale 行改为「certified 输出定义并支持 n≤20，n>20 超出范围（无质量
  承诺、无档位目标）」；grading-contract.md 新增 §0 Supported scale
  band（同义；并如实注明 20<n≤30 仍会出档位 token 但无支持承诺、
  n>30 由 GRADED_N_MAX 诚实不评级）；docs-consistency gate OK。
  **GRADED_N_MAX 30→20 的机器层收口列为 owner 决策**（改=现行代码对
  n30 拒评，11 张 certified_c 不可复现；不改=历史证书可复现、
  「不做」以文档承诺为准——默认不改）。
- **守卫静默根因链（12-31 深夜定案，n30 侧出范围不影响 kept tier）**：
  ①i12-run4（含范围门）静默=**n30>20 守卫禁用** ✓（字节=census 实锤
  回退历史）；②i12-run3（范围门前）静默=**stress 的 quick-score 在
  管线内缺席 `_scored`**（独立进程复现 stress quick-score 正常
  press0/pairs34——嫌疑=管线内缓存态污染，未定案）→ `_greps` 空 →
  守卫无家族可评；**已修**：守卫的 stress 改从候选全列表 `cands`
  取（「stress 必在内」字面落实，不依赖 cheap 预筛成败）——该修复
  将在 real30 重扫的 kept-tier uncertified 板上实证。先前登记的
  「评估器对 neato 读 cert_c 高估」假设**撤回**（无证据；i12 三次
  静默均有更简单解释）。fisheries 实证守卫全链诚实（胜者评估
  uncertified 与交付一致、repair-candidates 队列落位）。
- **待 owner**：real30 全量重扫（kept tier 2.2h）是否今晚跑；n≤20
  的下一步方向（83%→87% 试推 vs 项目收官）。
