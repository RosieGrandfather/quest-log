"""生成 sql-case「SQL 面试冲刺：速查 + Case Study 练习」。

  python3 tools/course/sqlcase/build.py

数据：
  cases.json —— 三个 case study 的表说明、题目、参考答案（SQLite 写法）、SQL Server 差异
  ladder.json —— 阶梯练习 26 题（A 连表热身 / B CASE WHEN / C CTE / D 窗口函数），来自 C:\projects\learning\SQL面试题\cases.js 的 LADDER
  db.sql     —— 练习数据库（自编的医疗器械分销商数据，2026 年 1–6 月），复制到 courses/sql-case/db.sql
内容块 sql-lab 的格式见 js/study/sqllab.js 开头的注释。
"""
import json, os, shutil, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from unitlib import dump, COURSES

COURSE = 'sql-case'
OUT = os.path.join(COURSES, COURSE)
os.makedirs(OUT, exist_ok=True)
shutil.copy(os.path.join(HERE, 'db.sql'), os.path.join(OUT, 'db.sql'))
CASES = {c['id']: c for c in json.load(open(os.path.join(HERE, 'cases.json'), encoding='utf-8'))}

T = lambda md: {'type': 'text', 'md': md.strip('\n')}
THINK = lambda q, a: {'type': 'think', 'q': q, 'a': a}
KW = lambda *items: {'type': 'keywords', 'items': [list(x) for x in items]}
def DEMO(id_, title, sql, zh=''):
    return {'type': 'sql-lab', 'db': 'db.sql', 'items': [{'id': id_, 'title': title, 'zh': zh, 'example': sql.strip('\n')}]}
def Q(q, options, answer, explain): return {'q': q, 'options': options, 'answer': answer, 'explain': explain}

REFS = {
    'sqlite': {'title': 'SQLite 官方文档：SQL 语法', 'url': 'https://www.sqlite.org/lang.html', 'note': '本课练习用的 SQLite 写法'},
    'window': {'title': 'SQLite 官方文档：窗口函数', 'url': 'https://www.sqlite.org/windowfunctions.html', 'note': 'OVER、PARTITION BY、窗口范围'},
    'over': {'title': 'Microsoft Learn：OVER 子句（T-SQL）', 'url': 'https://learn.microsoft.com/en-us/sql/t-sql/queries/select-over-clause-transact-sql', 'note': 'SQL Server 的窗口函数写法'},
    'datediff': {'title': 'Microsoft Learn：DATEDIFF（T-SQL）', 'url': 'https://learn.microsoft.com/en-us/sql/t-sql/functions/datediff-transact-sql', 'note': 'SQL Server 算日期差'},
    'lc': {'title': 'LeetCode：SQL 50 题学习计划', 'url': 'https://leetcode.com/studyplan/top-sql-50/', 'note': '做完本课后接着刷；可以选 MS SQL Server 写法'},
}

# ---------------------------------------------------------------- 题目的中文题意（英文题干在 cases.json）
ZH = {
 '1.1': ('按状态统计订单数', '统计 {{orders}} 表里每种 `status` 各有多少张订单，返回 `status` 和 `order_count`。'),
 '1.2': ('高价血压计', '从 {{products}} 找出 `category` 为 \'Blood Pressure\' 且 `unit_price` 大于 50 的产品，返回 `sku`、`product_name`、`unit_price`，价格从高到低。'),
 '1.3': ('从没下过单的客户', '找出 {{customers}} 里在 {{orders}} 中一张订单都没有的客户，返回 `customer_id`、`customer_name`。'),
 '1.4': ('各客户销售额', '只算 `status` = \'Shipped\' 的订单，按客户汇总销售额（{{order_lines}} 的 `qty` × `unit_price` 求和），返回 `customer_name` 和 `revenue`，从高到低。'),
 '1.5': ('高于平均值的订单', '订单金额 = 这张订单所有明细行的金额之和。找出金额高于所有订单平均金额的订单（不分状态），返回 `order_id`、`order_value`。'),
 '1.6': ('按月、按国家的销售额（行转列）', '只算 Shipped 订单，每个月一行、每个国家一列：返回 `month`（\'YYYY-MM\'）、`singapore`、`malaysia`、`vietnam`，按月份从早到晚；某国某月没有销售时显示 0。'),
 '1.7': ('累计销售额', '每个月的 Shipped 销售额，再加一列从 1 月开始的累计值，返回 `month`、`revenue`、`running_total`，按月份从早到晚。'),
 '1.8': ('环比增长', '每个月的 Shipped 销售额，加上上个月的销售额和增长百分比，返回 `month`、`revenue`、`prev_revenue`、`pct_change`（保留 1 位小数）；第一个月这两列是 NULL。'),
 '1.9': ('每个品类销售额前 2 的产品', '只算非 Cancelled 订单，找出每个 `category` 里销售额最高的 2 个产品，返回 `category`、`sku`、`revenue`、`rn`。'),
 '1.10': ('客户占所在国家的比例', '只算非 Cancelled 订单，算每个客户的销售额，以及它占所在国家总销售额的百分比，返回 `country`、`customer_name`、`revenue`、`pct_of_country`（1 位小数）。'),
 '1.11': ('买齐所有品类的客户', '在非 Cancelled 订单里，{{products}} 的每个 `category` 都至少买过一个产品的客户，返回 `customer_id`、`categories_bought`。'),
 '2.1': ('低于安全库存', '从 {{inventory}} 找出 `on_hand` 低于 `safety_stock` 的 SKU-仓库组合，返回 `sku`、`warehouse`、`on_hand`、`safety_stock` 和 `shortfall`（= safety_stock − on_hand），缺口从大到小。'),
 '2.2': ('按产品系列汇总库存', '`sku` 里连字符前面的字母是产品系列（\'BP-100\' → \'BP\'）。返回每个 `family` 在所有仓库的 `total_on_hand`，从大到小。'),
 '2.3': ('重复的订单行', '数据质量检查：{{order_lines}} 里同一个 `order_id` 的同一个 `sku` 应该只出现一次。找出违反的，返回 `order_id`、`sku`、`line_count`。'),
 '2.4': ('畅销 SKU', '在非 Cancelled 订单里，总销量超过 150 件的 SKU，返回 `sku`、`total_qty`。'),
 '2.5': ('每个 SKU 的主仓', '每个 `sku` 找出库存最多的仓库，以及它占这个 SKU 总库存的百分比，返回 `sku`、`warehouse`、`on_hand`、`pct_of_sku`（1 位小数）。'),
 '2.6': ('库存可覆盖月数', '可覆盖月数 = 所有仓库的 `on_hand` 合计 ÷ 平均每月销量（非 Cancelled 订单，1–6 月共 6 个月）。返回 `sku`、`total_on_hand`、`avg_monthly_qty`（1 位）、`months_cover`（1 位），覆盖月数从低到高。'),
 '3.1': ('承运商时效', '从 {{shipments}} 返回每个 `carrier`、发货票数 `shipments`，以及平均时效 `avg_lead_days`（`delivered_date` − `ship_date` 的天数平均值，1 位小数）。'),
 '3.2': ('3 天内送达率', '每个 `carrier` 发货后 3 天内送达的比例是多少？返回 `carrier` 和 `pct_within_3d`（1 位小数）。'),
 '3.3': ('每个客户的最新订单', '从 {{orders}} 返回每个客户最近的一张订单：`customer_id`、`order_id`、`order_date`、`status`。'),
 '3.4': ('未发货订单账龄', '以 \'2026-06-30\' 为基准，列出 Pending 订单的账龄天数和订单金额，返回 `order_id`、`customer_name`、`order_date`、`age_days`、`order_value`，最旧的在前。'),
 '3.5': ('合并成一张异常清单', '把两类异常合成一张表：(a) 以 \'2026-06-30\' 为基准超过 60 天的 Pending 订单，标为 \'Aged pending\'；(b) 从 `ship_date` 到 `delivered_date` 超过 5 天的发货，标为 \'Late delivery\'。返回 `exception_type`、`order_id`。'),
 '3.6': ('7 天内的再次下单', '找出同一客户 7 天内先后下的两张订单（不分状态），返回 `customer_id`、`first_order`、`second_order`、`days_apart`。每对只列一次，早的那张在前。'),
 '3.7': ('平均再下单间隔', '对下过 2 张及以上订单的客户，算相邻两张订单之间的平均间隔天数，返回 `customer_id`、`avg_gap_days`（1 位小数）。'),
 '3.8': ('客户下单数排名', '按订单数从多到少给客户排名，返回 `customer_id`、`order_count`、`rn`（ROW_NUMBER，并列时按 customer_id）、`rnk`（RANK）、`drnk`（DENSE_RANK），看并列时三者有什么不同。'),
 '3.9': ('按月订单数（含 0 单的月份）', '客户 \'Watsons SG\' 从 2026-01 到 2026-06 每个月的订单数，没有订单的月份显示 0，返回 `month`（\'YYYY-MM\'）和 `order_count`，从早到晚。'),
}
STORY_ZH = {
 '1': '你是一家医疗器械分销商的数据分析师，客户在新加坡、马来西亚和越南。销售总监想看 2026 年 1–6 月按客户、产品、月份的销售情况。每张订单有一行或多行明细，一行的销售额 = `qty` × `unit_price`。',
 '2': '供应链经理想知道哪里库存太低、现有库存够卖几个月，以及订单数据干不干净。库存分在三个仓库，需求来自订单明细。',
 '3': '运营负责人要监控各承运商的配送时效、追未发货订单，并了解客户多久再下一次单。只有已发货的订单才有发货记录。',
}
TABLE_ZH = {'customers': '每个客户一行', 'orders': '订单抬头，每张订单一行', 'order_lines': '订单明细，每张订单里的每个产品一行',
            'products': '产品主数据', 'inventory': '每个 SKU 在每个仓库一行（2026-06-30 的库存快照）', 'shipments': '每张已发货订单一行'}

def case_block(cid, ids):
    c = CASES[cid]
    items = []
    for q in c['qs']:
        if q['id'] not in ids: continue
        zh, qzh = ZH[q['id']]
        it = {k: q[k] for k in ('id', 'title', 'level', 'concept', 'q', 'hint', 'answer') if k in q}
        it.update(zh=zh, qzh=qzh)
        if q.get('ordered'): it['ordered'] = True
        if q.get('ss'): it['ss'] = q['ss']
        items.append(it)
    tables = [{'name': t['name'], 'desc': f"{t['desc']} {TABLE_ZH.get(t['name'], '')}".strip(), 'cols': t['cols']} for t in c['tables']]
    return {'type': 'sql-lab', 'db': 'db.sql',
            'case': {'title': f"Case {cid} · {c['title']}", 'story': c['story'] + '\n\n' + STORY_ZH[cid], 'tables': tables},
            'items': items}

units = []

# ================================================================ u01 速查（上）
units.append({
 'id': 'u01', 'title': 'SQL 速查（上）：查询骨架、筛选、排序与汇总', 'en': 'SQL Refresher I: Query Shape, Filtering, Sorting & Aggregates', 'minutes': 35,
 'objectives': [
  '按固定顺序写出一条查询：**SELECT → FROM → WHERE → GROUP BY → HAVING → ORDER BY (query clauses)**，并知道数据库实际的**执行顺序 (logical processing order)**',
  '用 WHERE 的比较、IN、BETWEEN、LIKE、**IS NULL** 筛选行，分清「放在 WHERE 里过滤」和「放在 SELECT 里变成一列」',
  '用 **聚合函数 (aggregate functions)** 和 **GROUP BY** 做汇总，记住「SELECT 里的列要么在 GROUP BY 里，要么在聚合函数里」',
  '知道空格、换行、缩进对 SQL 没有影响，会写 `--` 和 `/* */` 两种注释',
 ],
 'blocks': [
  T(r"""
### 一条查询的骨架

> **标准定义 · 查询语句 (SELECT statement)**
>
> 一条查询由若干子句组成，**书写顺序固定**：SELECT（要哪些列）→ FROM（哪张表）→ WHERE（筛选行）→ GROUP BY（分组）→ HAVING（筛选分组）→ ORDER BY（排序）→ LIMIT（取前几行）。不需要的子句可以省略，但顺序不能乱。
>
> *English: A query lists its clauses in a fixed order — SELECT, FROM, WHERE, GROUP BY, HAVING, ORDER BY, LIMIT. Only SELECT and FROM are required.*

**白话版：「像填一张固定格式的表单：先说要看什么，再说从哪拿、怎么筛、怎么分组、怎么排。」**

数据库**执行**的顺序和书写顺序不一样：**FROM → WHERE → GROUP BY → HAVING → SELECT → ORDER BY → LIMIT**。这解释了两个常见报错：

- WHERE 里不能用 SELECT 里起的别名：执行 WHERE 时，SELECT 还没执行，别名还不存在（SQL Server、Oracle 会报错；SQLite 比较宽松会放行，但别依赖它）
- 对汇总值（SUM、COUNT 的结果）筛选不能写在 WHERE，要写在 HAVING

文字值用**单引号** `'Shipped'`；关键词大小写不敏感，大写只是习惯；一条语句用分号 `;` 结束。

下面每个虚线框都是可以运行的例子：已经填好，进页面会自动跑一次。可以直接改了再点「▶ 运行」，改乱了点「恢复示例」。
"""),
  DEMO('r1', 'Query skeleton', """
SELECT order_id, order_date, status
FROM orders
WHERE status = 'Pending'
ORDER BY order_date
LIMIT 5;""", '查询骨架'),
  T(r"""
### SELECT 和 FROM：要哪些列、从哪张表

- `SELECT *` 是所有列，适合先看一眼数据长什么样；交答案时写清楚要哪几列
- **别名 (alias)**：`qty * unit_price AS line_value`，给计算出来的列起名字。没起别名时，数据库会把整个表达式当列名
- 可以在 SELECT 里直接做加减乘除
- `DISTINCT` 去掉重复的行：`SELECT DISTINCT country FROM customers`

**整数除法的坑**：两个整数相除结果还是整数，`7 / 2` 得 3，不是 3.5（SQL Server、SQLite 都是这样；MySQL 例外，会得 3.5）。算百分比时写 `100.0 * a / b`，让其中一边变成小数。
"""),
  DEMO('r2', 'Calculated column + alias', """
SELECT order_id, sku, qty, unit_price,
       qty * unit_price AS line_value,
       7 / 2   AS int_division,
       7.0 / 2 AS decimal_division
FROM order_lines
LIMIT 5;""", '计算列和别名'),
  T(r"""
### WHERE：筛选行

```text
=  <>  >  >=  <  <=          比较（<> 是「不等于」，也可以写 !=）
AND  OR  NOT                 组合条件；AND 和 OR 混用时加括号
IN ('SG-Tuas', 'VN-HCM')     在列表里
BETWEEN 50 AND 100           在范围内（两端都包含）
LIKE 'BP%'                   模糊匹配：% 代表任意多个字符，_ 代表一个字符
IS NULL / IS NOT NULL        是否为空；不能写 = NULL
```

存成 'YYYY-MM-DD' 格式的日期，按文字比较也是对的：`order_date >= '2026-03-01'`。
"""),
  DEMO('r3', 'WHERE with IN and comparison', """
SELECT sku, warehouse, on_hand, safety_stock
FROM inventory
WHERE warehouse IN ('SG-Tuas', 'MY-Shah Alam')
  AND on_hand < safety_stock;""", 'WHERE 筛选'),
  T(r"""
### IS NULL 放在哪里：WHERE 还是 SELECT

> **标准定义 · 空值 (NULL)**
>
> NULL 表示「未知 / 没有值」，不等于 0，也不等于空字符串。和 NULL 做任何比较（包括 `= NULL`）结果都不是「真」，所以判断空值只能用 `IS NULL` / `IS NOT NULL`。
>
> *English: NULL means unknown. Comparisons with NULL are never true, so test it with IS NULL.*

**白话版：「NULL 是一个问号，问号等不等于问号，谁也说不准。」**

`IS NULL` 是一个**判断**，结果是真或假：

- 放在 **WHERE** 里：只留下判断为真的行。这是最常用的写法
- 放在 **SELECT** 里：变成新的一列，每行显示判断结果。SQLite / MySQL 用 1 表示真、0 表示假。所以 `SELECT on_hand IS NULL` 显示 0 的意思是「on_hand **不是**空的」，不是「on_hand 等于 0」
- **SQL Server 不允许把判断直接放进 SELECT**，会报错。要写成 `CASE WHEN on_hand IS NULL THEN 1 ELSE 0 END`

下面的例子把两种写法放在一起对比。
"""),
  DEMO('r4', 'IS NULL as a column vs CASE WHEN', """
SELECT sku, warehouse, on_hand,
       on_hand IS NULL AS is_null_sqlite,
       CASE WHEN on_hand IS NULL THEN 1 ELSE 0 END AS is_null_any_db
FROM inventory
LIMIT 5;""", 'IS NULL 当成一列'),
  T(r"""
### ORDER BY 和 LIMIT

- `ORDER BY col` 默认从小到大，加 `DESC` 从大到小；多列排序用逗号：`ORDER BY country, revenue DESC`
- `LIMIT 5` 取前 5 行（SQLite、MySQL、PostgreSQL）。**SQL Server 写 `SELECT TOP 5 …`**
- 不写 ORDER BY，结果的顺序**没有保证**，同一条查询两次跑出来的顺序都可能不一样
"""),
  DEMO('r5', 'Top 3 most expensive products', """
SELECT sku, product_name, unit_price
FROM products
ORDER BY unit_price DESC
LIMIT 3;""", '最贵的 3 个产品'),
  T(r"""
### 格式和注释

SQL **不看空格、换行和缩进**（这点和 Python 完全不同），只认关键词和它们的顺序。整条查询写成一行，结果也一样。例外有三个：

- **引号里的空格算数**：`'Out of stock'` 和 `'Out  of stock'` 是两个不同的值
- 关键词之间至少要隔一个空格：`CASEWHEN` 会报错
- `--` 注释一直到**这一行结尾**，后面再写一个 `--` 也还是注释；换行后才恢复读代码。想在一行中间插注释，用 `/* … */`，它到 `*/` 就结束，也可以跨多行

考试时还是分行、缩进来写：每个大关键词各起一行，CASE 的每个 WHEN 各占一行，面试官好读，自己也好查漏掉的逗号和 END。
"""),
  DEMO('r6', 'Comments and formatting', """
-- 这一整行是注释
SELECT sku, /* 行中间的注释 */ on_hand
FROM inventory   -- 从这里到行尾都是注释 -- 这里也是
WHERE on_hand > 150;""", '两种注释'),
  T(r"""
### 聚合函数

> **标准定义 · 聚合函数 (aggregate function)**
>
> 把多行数据算成一个值的函数：`COUNT`（计数）、`SUM`（求和）、`AVG`（平均）、`MIN`、`MAX`。聚合函数会**跳过 NULL**（`COUNT(*)` 除外，它数的是行数）。
>
> *English: An aggregate function collapses many rows into one value; all except COUNT(\*) ignore NULLs.*

**白话版：「一列数字丢进去，出来一个数。」**

- `COUNT(*)`：有多少行
- `COUNT(col)`：这一列不是 NULL 的有多少行
- `COUNT(DISTINCT col)`：这一列有多少个不同的值

没有 GROUP BY 时，整张表算成一行。
"""),
  DEMO('r7', 'Aggregates over the whole table', """
SELECT COUNT(*)            AS lines,
       COUNT(DISTINCT sku) AS skus,
       SUM(qty)            AS units,
       AVG(unit_price)     AS avg_price
FROM order_lines;""", '整张表汇总'),
  T(r"""
### GROUP BY：分组汇总

> **标准定义 · 分组 (GROUP BY)**
>
> 按一列或几列的值把行分组，**每组输出一行**，聚合函数在每组里分别计算。SELECT 里的每一列，要么出现在 GROUP BY 里，要么包在聚合函数里。
>
> *English: GROUP BY returns one row per group; every selected column must be grouped or aggregated.*

**白话版：「Excel 的数据透视表：行标签就是 GROUP BY 的列，值就是聚合函数。」**

错误示例：`SELECT status, order_date, COUNT(*) FROM orders GROUP BY status`。一个 status 有很多张订单、很多个日期，数据库不知道该显示哪个 order_date。SQL Server 会直接报错；SQLite 不报错，但会随便挑一个，这更危险。
"""),
  DEMO('r8', 'Stock by warehouse', """
SELECT warehouse,
       COUNT(*)     AS skus,
       SUM(on_hand) AS total_units
FROM inventory
GROUP BY warehouse;""", '按仓库汇总'),
  T(r"""
### 这一节你要带走的三句话

1. 书写顺序 SELECT → FROM → WHERE → GROUP BY → HAVING → ORDER BY；执行顺序是 FROM → WHERE → GROUP BY → HAVING → SELECT → ORDER BY。
2. 判断空值用 `IS NULL`，放在 WHERE 里是过滤；放进 SELECT 是生成一列真 / 假（SQL Server 要用 CASE WHEN）。
3. GROUP BY 每组一行，SELECT 里没被聚合的列都要写进 GROUP BY。
"""),
  THINK('**（实践）** 改写 r8：只看 SG-Tuas 和 MY-Shah Alam 两个仓库，按总库存从大到小排。',
        '`SELECT warehouse, COUNT(*) AS skus, SUM(on_hand) AS total_units FROM inventory WHERE warehouse IN (\'SG-Tuas\', \'MY-Shah Alam\') GROUP BY warehouse ORDER BY total_units DESC;` 筛仓库是筛行，放 WHERE；ORDER BY 在 SELECT 之后执行，所以可以用别名 total_units。'),
  THINK('**（概念辨析）** `COUNT(*)` 和 `COUNT(delivered_date)` 在 shipments 表上什么时候结果不同？',
        '当 delivered_date 有 NULL 时。`COUNT(*)` 数所有行，`COUNT(delivered_date)` 只数这一列不为 NULL 的行。比如还在路上、没送达的发货，delivered_date 是空的，就不会被后者数进去。本课的练习数据里 delivered_date 没有空值，所以两者相等。'),
  THINK('**（联系工作）** 你在 Excel 里做过的哪些操作，分别对应 WHERE、GROUP BY 和 ORDER BY？',
        '筛选（Filter）对应 WHERE；数据透视表的行标签 + 求和 / 计数对应 GROUP BY + 聚合函数；排序（Sort）对应 ORDER BY。区别是 SQL 每一步都写成文字，可以保存、复用、给别人检查。'),
  KW(('查询语句', 'SELECT statement', '从表里取数据的语句，只读不改'),
     ('执行顺序', 'logical processing order', 'FROM → WHERE → GROUP BY → HAVING → SELECT → ORDER BY'),
     ('别名', 'alias', '用 AS 给列或表起的名字'),
     ('筛选条件', 'predicate', 'WHERE 后面的判断式'),
     ('空值', 'NULL', '未知 / 没有值，用 IS NULL 判断'),
     ('模糊匹配', 'LIKE', '% 代表任意多个字符，_ 代表一个字符'),
     ('去重', 'DISTINCT', '去掉完全相同的行'),
     ('聚合函数', 'aggregate function', 'COUNT、SUM、AVG、MIN、MAX'),
     ('分组', 'GROUP BY', '每组输出一行'),
     ('排序', 'ORDER BY', 'ASC 从小到大（默认），DESC 从大到小'),
     ('取前几行', 'LIMIT / TOP', 'SQLite、MySQL 用 LIMIT；SQL Server 用 TOP'),
     ('注释', 'comment', '-- 到行尾；/* … */ 到结束符')),
 ],
 'references': [REFS['sqlite'], {'title': 'Microsoft Learn：SELECT 语句（T-SQL）', 'url': 'https://learn.microsoft.com/en-us/sql/t-sql/queries/select-transact-sql', 'note': 'SQL Server 的写法和执行顺序'}, REFS['lc']],
 'quiz': {'questions': [
  Q('下面这条查询会怎样？\n\n```text\nSELECT status, COUNT(*) AS n\nFROM orders\nWHERE n > 5\nGROUP BY status;\n```',
    ['正常返回订单数大于 5 的状态', '报错：执行 WHERE 时，别名 n 还不存在', '正常返回所有状态，WHERE 被忽略', '报错：COUNT 不能和 GROUP BY 一起用'], 1,
    'WHERE 在 SELECT 之前执行，那时 n 还没算出来。对汇总结果筛选要写 `HAVING COUNT(*) > 5`。'),
  Q('在 SQL Server 里，下面这条语句输出什么？\n\n```text\nSELECT 7 / 2;\n```',
    ['3.5', '4', '3', '报错'], 2,
    '两个整数相除是整数除法，小数部分直接丢掉。要得到 3.5，写 `7.0 / 2` 或 `7 * 1.0 / 2`。'),
  Q('想找出还没送达（delivered_date 为空）的发货记录，正确的写法是：',
    ['WHERE delivered_date IS NULL', "WHERE delivered_date = ''", 'WHERE delivered_date = NULL', 'SELECT delivered_date IS NULL FROM shipments'], 0,
    '和 NULL 比较永远不为真，`= NULL` 一行也筛不出来；空字符串不是 NULL；把判断放进 SELECT 只是多一列真 / 假，不会过滤行。'),
 ]},
})

# ================================================================ u02 速查（下）
units.append({
 'id': 'u02', 'title': 'SQL 速查（下）：HAVING、JOIN、CASE、CTE、窗口函数与日期', 'en': 'SQL Refresher II: HAVING, JOIN, CASE, CTEs, Window Functions & Dates', 'minutes': 45,
 'objectives': [
  '分清 **WHERE 和 HAVING (row filter vs group filter)**，会用 **INNER JOIN / LEFT JOIN** 连表，并解释连表后行数为什么会变多',
  '用 **CASE WHEN** 做标签列和条件汇总',
  '知道 SELECT 的结果不会被保存，会用 **CTE (WITH)**、子查询或**临时表 (temp table)** 复用中间结果；分清只读的 SELECT 和会改表的语句',
  '读懂 **窗口函数 (window function)** 的 `OVER (PARTITION BY … ORDER BY …)`，会用 ROW_NUMBER 编号、用 LAG 取上一行',
  '把 SQLite 的日期写法（julianday、strftime）换成 SQL Server 的 DATEDIFF、FORMAT',
 ],
 'blocks': [
  T(r"""
### HAVING 和 WHERE

两个都是筛选，时间点不同：

- **WHERE** 在分组**之前**筛**行**，不能用 SUM、COUNT
- **HAVING** 在分组**之后**筛**组**，SUM、COUNT 的条件写在这里

下面的例子：先用 WHERE 只留 Shipped 的订单，分组后再用 HAVING 只留下发货订单数 ≥ 5 的客户。
"""),
  DEMO('r9', 'WHERE then HAVING', """
SELECT customer_id, COUNT(*) AS shipped_orders
FROM orders
WHERE status = 'Shipped'
GROUP BY customer_id
HAVING COUNT(*) >= 5;""", '先 WHERE 再 HAVING'),
  T(r"""
### JOIN：把表连起来

> **标准定义 · 连接 (JOIN)**
>
> 按两张表里对应的键（如 `orders.customer_id = customers.customer_id`）把行配对。**INNER JOIN**（也可以只写 JOIN）只保留两边都配得上的行；**LEFT JOIN** 保留左表所有行，右表配不上时右边的列是 NULL。
>
> *English: INNER JOIN keeps matching rows only; LEFT JOIN keeps every left-table row and fills unmatched right-side columns with NULL.*

**白话版：「Excel 的 VLOOKUP：INNER 是查不到就删掉这行，LEFT 是查不到就留着、显示 #N/A。」**

- 给表起短别名（`orders o`、`customers c`），列名前加上别名，避免两张表有同名列时分不清
- **找「没有的东西」用 LEFT JOIN + IS NULL**：比如没下过单的客户
- **行数会变多**：订单抬头连订单明细，一张订单有 3 行明细就会变成 3 行，抬头信息重复 3 次。这是正常的；但如果把两张明细表（比如库存和销售）直接连起来再求和，数字会被放大。正确做法是各自先汇总，再连接
"""),
  DEMO('r10', 'INNER JOIN', """
SELECT o.order_id, c.customer_name, c.country, o.status
FROM orders o
JOIN customers c ON c.customer_id = o.customer_id
LIMIT 8;""", '内连接'),
  DEMO('r11', 'LEFT JOIN to find missing rows', """
SELECT c.customer_id, c.customer_name, o.order_id
FROM customers c
LEFT JOIN orders o ON o.customer_id = c.customer_id
WHERE o.order_id IS NULL;""", '用 LEFT JOIN 找没下过单的客户'),
  T(r"""
### CASE WHEN：SQL 里的 if / else

```text
CASE WHEN 条件1 THEN 值1
     WHEN 条件2 THEN 值2
     ELSE 其他值
END
```

从上往下判断，碰到第一个成立的就返回，后面的不再看。两种常见用法：

- 做标签列（下面的例子）
- **条件汇总**：`SUM(CASE WHEN status = 'Shipped' THEN 1 ELSE 0 END)` 数出 Shipped 的个数；把行转成列（Case 1.6）也是这个写法
"""),
  DEMO('r12', 'Stock flag with CASE', """
SELECT sku, warehouse, on_hand, safety_stock,
       CASE WHEN on_hand = 0            THEN 'Out of stock'
            WHEN on_hand < safety_stock THEN 'Below safety'
            ELSE 'OK' END AS stock_flag
FROM inventory;""", '库存标签'),
  T(r"""
### 查询结果不会被保存：CTE、子查询、临时表

`SELECT … ;` 跑完只是把结果**显示**出来，并没有存进任何地方。下一条查询里写 `FROM order_totals`，数据库会报「找不到这张表」。（在这个页面里一次跑多条语句时，只显示最后一条的结果；在 SSMS 里会出现多个结果表格，但不管哪种工具，前面的结果都没被保存。）

想复用中间结果，有三种办法：

| 方法 | 能用多久 | 写法 |
|---|---|---|
| **CTE（WITH）** | 只在**这一条**语句里 | `WITH t AS (SELECT …) SELECT … FROM t;` |
| **子查询 (subquery)** | 同上，写成嵌套 | `SELECT … FROM (SELECT …) t;` |
| **临时表 (temp table)** | 同一个连接里一直能用 | SQLite：`CREATE TEMP TABLE t AS SELECT …;` SQL Server：`SELECT … INTO #t FROM …;` |

笔试一般要求交一条查询，默认用 CTE。CTE 从上往下读，写的时候可以先单独跑里面那段 SELECT，确认对了再包进 `WITH … AS ( )`，接着写外层。
"""),
  DEMO('r13', 'CTE', """
WITH order_totals AS (
  SELECT order_id, SUM(qty * unit_price) AS order_value
  FROM order_lines
  GROUP BY order_id
)
SELECT *
FROM order_totals
WHERE order_value > 5000
ORDER BY order_value DESC;""", '用 CTE 复用中间结果'),
  DEMO('r14', 'Temp table (two statements, run together)', """
CREATE TEMP TABLE big_orders AS
SELECT order_id, SUM(qty * unit_price) AS order_value
FROM order_lines
GROUP BY order_id
HAVING SUM(qty * unit_price) > 5000;

SELECT COUNT(*) AS n_big_orders FROM big_orders;""", '临时表：存下来再查'),
  T(r"""
临时表会真的建在这个页面的数据库里。再运行一次 r14 会报「表已存在」，点本页底部的「重置数据库」就恢复原样。

**哪些语句会改动数据库**

- 改**结构**：`CREATE TABLE`、`ALTER TABLE`、`DROP TABLE`
- 改**数据**：`INSERT`（加行）、`UPDATE`（改值）、`DELETE`（删行）
- `SELECT` 只读，不管写得多复杂都不会改任何数据
- `SELECT … INTO 新表`（SQL Server）= 建表 + 插入数据一步完成；`#` 开头是临时表，断开连接就消失，不带 `#` 是永久表。MySQL / SQLite 写成 `CREATE TABLE 新表 AS SELECT …`
- `UPDATE` / `DELETE` 忘了写 WHERE 会改掉整张表。动手前先用同样的 WHERE 写一条 SELECT，确认行数对了再改

DA 笔试基本只考 SELECT，这些知道用途就够了。
"""),
  T(r"""
### 窗口函数：分组计算，但不压扁行

> **标准定义 · 窗口函数 (window function)**
>
> 对「和当前行相关的一组行」做计算，把结果作为新的一列附在**每一行**上，行数不变。写法是 `函数() OVER (PARTITION BY 分组列 ORDER BY 排序列)`：PARTITION BY 决定怎么分组（可省略，省略就是整张表一组），ORDER BY 决定组内的先后顺序。
>
> *English: A window function computes across a set of related rows and returns a value for every row, without collapsing them like GROUP BY.*

**白话版：「GROUP BY 是把每组压成一行；窗口函数是每行都留着，旁边加一列『我在组里排第几 / 上一行是多少』。」**

用一个 5 行的小例子：

| customer_id | order_date | ROW_NUMBER() OVER (PARTITION BY customer_id ORDER BY order_date) | LAG(order_date) OVER (同上) |
|---|---|---|---|
| 1 | 01-10 | 1 | NULL |
| 1 | 02-03 | 2 | 01-10 |
| 1 | 03-15 | 3 | 02-03 |
| 2 | 01-12 | **1**（换客户，重新编号） | NULL（换客户，没有上一行） |
| 2 | 02-20 | 2 | 01-12 |

几个容易混的点：

- `ROW_NUMBER()`、`RANK()`、`LAG()` 后面**必须跟 OVER**；PARTITION BY 只能写在 `OVER ( )` 括号里
- PARTITION BY **不看行在表里原来的位置**：customer 1 的行就算在表里和 customer 2 穿插着，也会被归到同一组、按日期连续编号
- `OVER ( )` **里面**的 ORDER BY 决定组内编号的顺序、谁是「上一行」；查询**最后**的 ORDER BY 只决定结果怎么排给你看，删掉它编号也不变
- SQL Server 里，排名类函数的 `OVER ( )` 必须写 ORDER BY
- 窗口函数在 SELECT 这一步才算出来，**不能写在 WHERE 里**。要「每个客户的第一张订单」，先在 CTE 里算出编号，外层再 `WHERE rn = 1`

常用的几个：`ROW_NUMBER`（1, 2, 3, 4 连续编号）、`RANK`（1, 2, 2, 4 并列后跳号）、`DENSE_RANK`（1, 2, 2, 3 并列后不跳号）、`LAG` / `LEAD`（取上一行 / 下一行）、`SUM(…) OVER`（累计或组内合计）。
"""),
  DEMO('r15', 'ROW_NUMBER and LAG', """
SELECT customer_id, order_id, order_date,
       ROW_NUMBER() OVER (PARTITION BY customer_id ORDER BY order_date) AS nth_order,
       LAG(order_date) OVER (PARTITION BY customer_id ORDER BY order_date) AS previous_order
FROM orders
ORDER BY customer_id, order_date;""", '组内编号和上一行'),
  T(r"""
### LAG 能干什么

只要问题里有「跟上次比」「跟上个月比」「变化了多少」，基本就要用 LAG，相当于 Excel 里引用上一格（`=B3-B2`）。不用 LAG 的话，要把表和自己 JOIN 一次，写起来麻烦得多。

| 问题 | 写法 |
|---|---|
| 客户多久下一次单（补货周期） | 本次下单日期 − LAG(下单日期)，再取平均（Case 3.7） |
| 这个月比上个月涨了多少 | 本月 − LAG(本月)，再除以 LAG(本月)（Case 1.8） |
| 某个 SKU 有没有调过价 | `unit_price <> LAG(unit_price)` 的行就是调价点 |
| 每天库存变动多少 | 今天库存 − LAG(今天库存) |

`LEAD` 方向相反，取**下一行**。
"""),
  T(r"""
### 日期：各家数据库差别最大的地方

SQLite 没有真正的日期类型，'2026-06-30' 只是一串文字，不能直接相减。`julianday()` 把日期换成「从公元前 4713 年起算的天数」（天文学用的儒略日，所以单独看是一个两百多万、带 .5 的数），**两个相减就是相隔的天数**。和 Excel 一样：Excel 的日期其实也是一个数字（从 1900 年起算的天数），所以能直接 `=B2-A2`。

| 用途 | SQLite（本课） | SQL Server | MySQL |
|---|---|---|---|
| 月份标签 | `strftime('%Y-%m', d)` | `FORMAT(d, 'yyyy-MM')` | `DATE_FORMAT(d, '%Y-%m')` |
| 相隔天数 | `julianday(b) - julianday(a)` | `DATEDIFF(day, a, b)` | `DATEDIFF(b, a)` |
| 加 7 天 | `date(d, '+7 day')` | `DATEADD(day, 7, d)` | `DATE_ADD(d, INTERVAL 7 DAY)` |
| 今天 | `date('now')` | `CAST(GETDATE() AS date)` | `CURDATE()` |

SQL Server 的 `DATEDIFF(day, a, b)` 是**早的日期在前**；它返回整数，所以 `AVG(DATEDIFF(…))` 也是整数，要小数写 `AVG(1.0 * DATEDIFF(…))`。
"""),
  DEMO('r16', 'Days between two dates', """
SELECT order_id, ship_date, delivered_date,
       julianday(delivered_date) - julianday(ship_date) AS lead_days
FROM shipments
ORDER BY lead_days DESC
LIMIT 5;""", '算相隔天数'),
  T(r"""
### 这一节你要带走的三句话

1. 找「没有的东西」用 LEFT JOIN + IS NULL；两张明细表要各自先汇总再连接，否则数字会被放大。
2. SELECT 的结果不会被保存；一条语句里复用中间结果用 CTE，跨语句用临时表。
3. 窗口函数 = 分组计算但保留每一行；`OVER` 里的 ORDER BY 决定组内顺序，窗口函数不能写在 WHERE 里。
"""),
  THINK('**（实践）** 改写 r15：只返回每个客户的**第一张**订单。',
        '`WITH r AS (SELECT customer_id, order_id, order_date, ROW_NUMBER() OVER (PARTITION BY customer_id ORDER BY order_date) AS rn FROM orders) SELECT customer_id, order_id, order_date FROM r WHERE rn = 1;` 窗口函数不能直接写在 WHERE 里，所以先在 CTE 里算出 rn，外层再筛。要最新一张，把 OVER 里的排序改成 `ORDER BY order_date DESC`。'),
  THINK('**（概念辨析）** `SELECT customer_id, COUNT(*) FROM orders GROUP BY customer_id` 和 `SELECT customer_id, COUNT(*) OVER (PARTITION BY customer_id) FROM orders` 各返回几行？',
        '第一条每个客户一行（有订单的客户数）；第二条行数和 orders 表一样多（40 行），每一行旁边都附上这个客户的订单总数。这就是「压扁」和「不压扁」的区别。'),
  THINK('**（联系工作）** 在「Excel → SQL Server → Power BI」这类报表流程里，哪些计算适合先用 SQL 的窗口函数算好，而不是放到 Power BI 里用 DAX？',
        '需要逐行「排名、取上一行、组内累计」又要在数据进入模型之前就算好的地方，比如每个供应商最近一次交货、每张 PO 距上一张的间隔天数。在 SQL 里算好，模型更简单，刷新也更快；要随切片器动态变化的计算（比如跟着筛选变的排名）才放在 DAX 里。'),
  KW(('分组后筛选', 'HAVING', '对汇总值筛选，在 GROUP BY 之后执行'),
     ('内连接', 'INNER JOIN', '只保留两边都配得上的行'),
     ('左连接', 'LEFT JOIN', '保留左表所有行，配不上的右边为 NULL'),
     ('行数放大', 'row fan-out', '一对多连接后，「一」那边的行被重复'),
     ('条件判断', 'CASE WHEN', 'SQL 里的 if / else'),
     ('条件汇总', 'conditional aggregation', 'SUM(CASE WHEN … THEN … ELSE 0 END)'),
     ('公用表表达式', 'CTE (WITH)', '只在当前语句里有效的「命名中间结果」'),
     ('子查询', 'subquery', '写在另一条查询里面的查询'),
     ('临时表', 'temp table', '同一连接里可以反复用；SQL Server 以 # 开头'),
     ('窗口函数', 'window function', '分组计算但保留每一行'),
     ('分区', 'PARTITION BY', '窗口函数的分组方式'),
     ('上一行 / 下一行', 'LAG / LEAD', '取组内前一行 / 后一行的值'),
     ('日期差', 'DATEDIFF', 'SQL Server 算相隔天数：DATEDIFF(day, 早, 晚)'),
     ('数据定义 / 数据操作', 'DDL / DML', 'CREATE、DROP 改结构；INSERT、UPDATE、DELETE 改数据')),
 ],
 'references': [REFS['window'], REFS['over'], REFS['datediff'], REFS['sqlite']],
 'quiz': {'questions': [
  Q('一列的值依次是 100、90、90、80，按从大到小排。`RANK()` 给 80 的排名是：',
    ['3', '2', '5', '4'], 3,
    'RANK 并列后跳号：1、2、2、4。DENSE_RANK 不跳号，会给 3；ROW_NUMBER 连续编号，也是 4，但两个 90 会被分成 2 和 3。'),
  Q('上一条查询 `SELECT … FROM order_lines GROUP BY order_id;` 已经跑完，想在下一条查询里用它的结果，应该：',
    ['把它存成临时表（SQLite：CREATE TEMP TABLE … AS SELECT；SQL Server：SELECT … INTO #t）', '直接在下一条里写 FROM 上一条查询的别名', '去掉上一条末尾的分号，结果就会保留', '在上一条末尾加 ORDER BY，结果就会保存'], 0,
    'SELECT 的结果只是显示，不会保存。要跨语句复用，存成临时表；在同一条语句里复用，用 CTE。'),
  Q('`customers LEFT JOIN orders ON …` 之后加上 `WHERE o.order_id IS NULL`，得到的是：',
    ['所有客户', '没下过单的客户', '下过单的客户', '订单里找不到客户的订单'], 1,
    'LEFT JOIN 保留所有客户，没有订单的客户在订单这一侧是 NULL；再筛 order_id IS NULL，剩下的就是没下过单的客户。'),
 ]},
})

# ================================================================ case 单元
APPROACH = T(r"""
### 做题方法

1. 先看**预期结果**：要几列、叫什么名字、大概几行，顺序要不要一致
2. 找出要用哪几张表，先写 FROM 和 JOIN，跑一下看连起来对不对
3. 再加 WHERE、GROUP BY，最后写 SELECT 的列和别名
4. 题目里有「每个……的前几名」「上一个」「累计」，基本就是窗口函数；有「先算出……再……」就用 CTE 分步写
5. 点「检查答案」：会告诉你是列数、行数、值还是顺序不对

判题时只看列的个数和每行的值（数字保留 2 位小数比较），不看列名；但面试时列名要按题目写。参考答案是 SQLite 写法，和 SQL Server 不同的地方在「提示」和答案下方注明。
""")

def case_unit(uid, title, en, minutes, cid, ids, objectives, kw, quiz, extra=None, refs=None):
    blocks = ([APPROACH] if uid == 'u03' else []) + [case_block(cid, ids)] + (extra or []) + [kw]
    return {'id': uid, 'title': title, 'en': en, 'minutes': minutes, 'objectives': objectives, 'blocks': blocks,
            'references': refs or [REFS['sqlite'], REFS['lc']], 'quiz': {'questions': quiz}}

# ================================================================ 阶梯练习（每题只比上一题多一样新东西；数据见 ladder.json）
import re as _re
LADDER = json.load(open(os.path.join(HERE, 'ladder.json'), encoding='utf-8'))
def _md(h): return _re.sub(r'</?b>', '**', h.replace('<br><br>', '\n\n').replace('<br>', '\n'))
def ladder_block(prefix):
    items = []
    for q in LADDER['qs']:
        if not q['id'].startswith(prefix): continue
        it = {k: q[k] for k in ('id', 'title', 'level', 'concept', 'new', 'q', 'qzh', 'hint', 'answer', 'ss') if k in q}
        if q.get('ordered'): it['ordered'] = True
        items.append(it)
    tables = [{'name': t['name'], 'desc': f"{t['desc']} {TABLE_ZH.get(t['name'], '')}".strip(), 'cols': t['cols']} for t in CASES['1']['tables']]
    if prefix in ('C', 'D'):
        tables += [{'name': t['name'], 'desc': f"{t['desc']} {TABLE_ZH.get(t['name'], '')}".strip(), 'cols': t['cols']} for t in CASES['2']['tables'] if t['name'] == 'inventory']
    return {'type': 'sql-lab', 'db': 'db.sql',
            'case': {'title': '阶梯练习 · Step by step', 'story': _md(LADDER['story']), 'tables': tables, 'collapsed': True},
            'items': items}
def ladder_unit(uid, title, en, minutes, prefixes, objectives, kw, quiz):
    return {'id': uid, 'title': title, 'en': en, 'minutes': minutes, 'objectives': objectives,
            'blocks': [ladder_block(p) for p in prefixes] + [kw],
            'references': [REFS['sqlite'], REFS['lc']], 'quiz': {'questions': quiz}}

units.append(ladder_unit('l1', '阶梯练习（一）：连表热身 + CASE WHEN', 'Step-by-step I: Joins Warm-up & CASE WHEN', 45, ['A', 'B'],
  ['从 Case 1.4 的难度起步：**JOIN + GROUP BY + WHERE** 热身',
   '用 **CASE WHEN** 给每行贴标签，按标签分组',
   '把 CASE 放进 SUM，做 **条件计数 / 条件汇总**，最后写出 Case 1.6 的行转列'],
  KW(('条件表达式', 'CASE WHEN', 'SQL 里的 if：CASE WHEN 条件 THEN 值 … ELSE 值 END'),
     ('条件汇总', 'conditional aggregation', 'SUM(CASE WHEN … THEN 1 ELSE 0 END) 计数；THEN 金额 就是条件求和'),
     ('行转列', 'pivot', '每个类别一个 SUM(CASE …) 列')),
  [Q('`CASE WHEN qty >= 20 THEN \'Standard\' WHEN qty >= 50 THEN \'Bulk\' ELSE \'Small\' END`，qty = 80 时返回：',
     ["'Bulk'", "'Standard'", "'Small'", 'NULL'], 1,
     'CASE 从上往下判断，命中第一个就停。80 先满足 >= 20，所以是 Standard；范围要从严到宽写（先 >= 50）。'),
   Q('B3 里写 `GROUP BY size`（SELECT 里的别名），哪种数据库会报错？',
     ['SQLite', 'MySQL', 'SQL Server', 'PostgreSQL'], 2,
     'SQL Server 和 Oracle 按标准执行顺序，GROUP BY 时别名还不存在，要把整段 CASE 再写一遍，或者先放进 CTE。'),
  ]))

units.append(ladder_unit('l2', '阶梯练习（二）：CTE（WITH … AS）', 'Step-by-step II: CTEs (WITH … AS)', 40, ['C'],
  ['用 **CTE** 先算出中间结果、起名字，再在外层筛选、汇总',
   '把 CTE 和 **CASE、JOIN** 组合使用',
   '写 **两个 CTE**：一个用另一个的结果，或两个各自汇总后再 JOIN（避免行数放大）'],
  KW(('公用表表达式', 'CTE (WITH … AS)', '给一段查询起名字，后面当成一张表用'),
     ('分步写', 'step-by-step query', '先算每单金额，再算平均，再比较'),
     ('行数放大', 'fan-out', '两张多行表直接 JOIN，数字被重复计算；先各自汇总再连')),
  [Q('C3 要找「金额高于平均值」的订单，为什么不能直接写 `WHERE order_value > AVG(order_value)`？',
     ['因为 AVG 只能用在 SELECT 里', '因为 WHERE 在分组之前执行，不能直接用聚合函数；要先用 CTE 或子查询算出平均值', '因为 order_value 是别名', '因为 AVG 返回小数'], 1,
     'WHERE 逐行筛选，那时还没有「所有订单的平均值」；聚合要在子查询或 CTE 里先算好。'),
   Q('写两个 CTE 时，正确的语法是：',
     ['WITH a AS (…) WITH b AS (…) SELECT …', 'WITH a, b AS (…) SELECT …', 'WITH (a AS …; b AS …) SELECT …', 'WITH a AS (…), b AS (…) SELECT …'], 3,
     '只写一个 WITH，多个 CTE 用逗号隔开；后面的 CTE 可以引用前面的。'),
  ]))

units.append(ladder_unit('l3', '阶梯练习（三）：窗口函数', 'Step-by-step III: Window Functions', 35, ['D'],
  ['用 **ROW_NUMBER() OVER** 编号，加 **PARTITION BY** 分组编号',
   '把窗口函数放进 CTE，外层筛 `rn = 1` 取每组第一',
   '用 `SUM() OVER (ORDER BY …)` 算累计值，用 **LAG** 取上一行，算环比（Case 1.7、1.8）'],
  KW(('窗口函数', 'window function', '在每行旁边附上一个按组 / 按顺序算出来的值，行数不变'),
     ('分区', 'PARTITION BY', '窗口里的「分组」，每组各自编号或汇总'),
     ('上一行', 'LAG', '取同一窗口里上一行的值')),
  [Q('`ROW_NUMBER() OVER (PARTITION BY category ORDER BY unit_price DESC)` 和 `GROUP BY category` 最大的区别是：',
     ['窗口函数不减少行数，每行都保留；GROUP BY 每组压成一行', '没有区别', 'GROUP BY 更快', '窗口函数不能排序'], 0,
     '窗口函数只是在每行旁边加一列，原来的行都还在；GROUP BY 会把每组合成一行。'),
   Q('D3 要取每个类别最贵的产品，为什么要把 D2 放进 CTE，再在外面写 `WHERE rn = 1`？',
     ['因为 CTE 更快', '因为 ROW_NUMBER 只能在 CTE 里用', '因为窗口函数在 SELECT 阶段才算出来，同一层的 WHERE 还看不到 rn', '因为 rn 是保留字'], 2,
     '执行顺序是 WHERE 在 SELECT 之前；要在外面一层才能筛窗口函数的结果。'),
  ]))

units.append(case_unit('u03', 'Case 1 销售表现（上）：分组、连表、子查询与行转列', 'Case 1 Sales Performance I: Grouping, Joins, Subqueries & Pivot', 40, '1',
  ['1.1', '1.2', '1.3', '1.4', '1.5', '1.6'],
  ['按「先看预期结果 → 定表 → JOIN → 筛选分组 → 选列」的顺序做题',
   '用 **多表连接 (multi-table JOIN)** 算销售额，用 **LEFT JOIN + IS NULL** 找缺失记录',
   '用 **CTE** 和标量子查询，把每行和「整体平均值」比较',
   '用 **条件汇总 (conditional aggregation)** 把行转成列（pivot）'],
  KW(('销售额', 'revenue', 'qty × unit_price 求和'), ('订单抬头 / 明细', 'header / lines', 'orders 一单一行，order_lines 一个产品一行'),
     ('标量子查询', 'scalar subquery', '只返回一个值的子查询，可以直接拿来比较'), ('行转列', 'pivot', '用 SUM(CASE WHEN …) 把类别变成列'),
     ('多表连接', 'multi-table JOIN', 'customers → orders → order_lines 一路连下去')),
  [Q('题 1.4 只算 Shipped 订单。`o.status = \'Shipped\'` 这个条件应该写在哪里？',
     ['HAVING，因为它和销售额有关', 'ORDER BY 前面', 'WHERE，因为它筛的是单行订单，在分组之前就该去掉', 'SELECT 里，用 CASE 标出来'], 2,
     'status 是每一行的属性，不是汇总值，应在分组前用 WHERE 去掉；HAVING 用来筛 SUM、COUNT 这类汇总结果。'),
   Q('想把「每月、每个国家」的销售额做成「每月一行、每国一列」，最通用的写法是：',
     ['SUM(CASE WHEN c.country = \'Singapore\' THEN ol.qty * ol.unit_price ELSE 0 END) AS singapore', 'GROUP BY month, country 就会自动变成列', 'ORDER BY country', 'SELECT DISTINCT country'], 0,
     '条件汇总在各家数据库都能用；GROUP BY month, country 得到的是「每月每国一行」的长表，不是列。SQL Server 还有 PIVOT 运算符，但 CASE WHEN 更通用。'),
   Q('找「从没下过单的客户」时，如果把 LEFT JOIN 换成 INNER JOIN，结果会是：',
     ['和原来一样', '返回所有客户', '报错', '一行都没有'], 3,
     'INNER JOIN 只保留配得上的行，没下过单的客户根本不会出现，再筛 order_id IS NULL 就一行都不剩。'),
  ]))

units.append(case_unit('u04', 'Case 1 销售表现（下）：累计、环比、Top N 与占比', 'Case 1 Sales Performance II: Running Totals, MoM, Top N & Shares', 45, '1',
  ['1.7', '1.8', '1.9', '1.10', '1.11'],
  ['用 `SUM() OVER (ORDER BY …)` 算 **累计值 (running total)**',
   '用 **LAG** 算 **环比 (month-over-month)** 增长率，并处理第一个月的 NULL',
   '用 **ROW_NUMBER + PARTITION BY** 做 **每组前 N 名 (top N per group)**',
   '用 `SUM() OVER (PARTITION BY …)` 算 **组内占比**，用 `HAVING COUNT(DISTINCT …) = (子查询)` 找「全都有」的记录'],
  KW(('累计值', 'running total', 'SUM(x) OVER (ORDER BY 时间)'), ('环比', 'month-over-month (MoM)', '（本月 − 上月）÷ 上月'),
     ('每组前 N 名', 'top N per group', 'ROW_NUMBER() OVER (PARTITION BY 组 ORDER BY 值 DESC) ≤ N'),
     ('组内占比', 'share of group total', 'x ÷ SUM(x) OVER (PARTITION BY 组)'), ('关系除法', 'relational division', '「买齐所有品类」这类「全部都有」的问题')),
  [Q('题 1.9 为什么要先在 CTE 里算出 rn，再在外层写 `WHERE rn <= 2`？',
     ['因为 CTE 运行更快', '因为窗口函数在 SELECT 阶段才算出来，WHERE 执行时它还不存在', '因为 ROW_NUMBER 只能在 CTE 里用', '因为 WHERE 不能和 ORDER BY 一起用'], 1,
     '执行顺序是 WHERE 在 SELECT 之前，窗口函数的结果在 SELECT 阶段才产生，所以要放进 CTE 或子查询，外层再筛。'),
   Q('题 1.8 里，第一个月的 `pct_change` 为什么是 NULL？',
     ['因为第一个月没有销售', '因为 ROUND 不能处理第一行', '因为数据缺失', '因为第一个月没有上一行，LAG 返回 NULL，任何数和 NULL 运算都得 NULL'], 3,
     'LAG 在组内第一行取不到上一行，返回 NULL；NULL 参与加减乘除结果都是 NULL。'),
   Q('`SUM(revenue) OVER (PARTITION BY country)` 的作用是：',
     ['把每个国家压成一行', '算出从第一行到当前行的累计值', '在每一行旁边附上这个客户所在国家的总销售额', '按国家排序'], 2,
     '没有 ORDER BY 的 SUM OVER (PARTITION BY …) 是组内合计，每行都附上同一个总数，行数不变；加了 ORDER BY 才变成累计。'),
  ]))

units.append(case_unit('u05', 'Case 2 库存与补货：安全库存、字符串、查重复与覆盖月数', 'Case 2 Inventory & Replenishment: Safety Stock, Strings, Duplicates & Months of Cover', 40, '2',
  ['2.1', '2.2', '2.3', '2.4', '2.5', '2.6'],
  ['用计算列和 WHERE 找出 **低于安全库存 (below safety stock)** 的 SKU-仓库',
   '用 **字符串函数 (string functions)** 截取产品系列，并知道 SQL Server 的对应写法',
   '用 `GROUP BY … HAVING COUNT(*) > 1` 做 **重复检查 (duplicate check)**',
   '先分别汇总再连接，算出 **库存可覆盖月数 (months of cover)**，避免 **行数放大 (fan-out)**'],
  KW(('安全库存', 'safety stock', '仓库至少要保有的数量'), ('缺口', 'shortfall', 'safety_stock − on_hand'),
     ('截取字符串', 'SUBSTR / LEFT', 'SQLite：SUBSTR(s, 1, n)；SQL Server：LEFT(s, n)'), ('查找位置', 'INSTR / CHARINDEX', '某个字符在字符串里的位置'),
     ('重复检查', 'duplicate check', 'GROUP BY 应唯一的列 HAVING COUNT(*) > 1'), ('可覆盖月数', 'months of cover', '库存 ÷ 平均月销量')),
  [Q('题 2.6 为什么要把库存和销量**各自先汇总**再连接，而不是直接把 inventory 和 order_lines 连起来求和？',
     ['因为直接连接会报错', '因为 inventory 每个 SKU 有 3 行（3 个仓库），直接连接后每行销量会被重复 3 次，库存也会按销售行数被重复', '因为 SUM 不能跨表', '因为 SQLite 不支持两张表的 JOIN'], 1,
     '两张都是「一个 SKU 多行」的表，直接连接是多对多，两边的数字都会被放大。各自先 GROUP BY sku 变成一 SKU 一行，再连接就安全了。'),
   Q('SQLite 的 `SUBSTR(sku, 1, INSTR(sku, \'-\') - 1)` 在 SQL Server 里应该写成：',
     ["SUBSTRING_INDEX(sku, '-', 1)", "SPLIT(sku, '-')", "LEFT(sku, CHARINDEX('-', sku) - 1)", 'TOP(sku, 2)'], 2,
     'SQL Server 用 CHARINDEX 找位置、LEFT 取左边几位；SUBSTRING_INDEX 是 MySQL 的写法。'),
   Q('检查 order_lines 里「同一订单同一 SKU 出现多次」，正确的写法是：',
     ['GROUP BY order_id, sku HAVING COUNT(*) > 1', 'SELECT DISTINCT order_id, sku', 'WHERE COUNT(*) > 1', 'ORDER BY order_id, sku'], 0,
     '按应该唯一的列组合分组，组里超过一行就是重复；COUNT 不能写在 WHERE 里；DISTINCT 只是去重显示，找不出哪些重复了。'),
  ]))

units.append(case_unit('u06', 'Case 3 客户与配送（上）：时效、准时率、最新记录与异常清单', 'Case 3 Customers & Delivery I: Lead Time, On-time Rate, Latest Rows & Exception Lists', 35, '3',
  ['3.1', '3.2', '3.3', '3.4', '3.5'],
  ['用日期差算 **配送时效 (lead time)**，并知道 SQL Server 的 DATEDIFF 返回整数',
   '用 `AVG(CASE WHEN … THEN 1 ELSE 0 END)` 算 **比例 (rate)**',
   '用 ROW_NUMBER 取 **每组最新一条 (latest row per group)**',
   '用 **UNION ALL** 把两类检查结果合成一张 **异常清单 (exception list)**'],
  KW(('配送时效', 'lead time', '送达日期 − 发货日期'), ('准时率', 'on-time rate', '按时送达的比例'),
     ('账龄', 'ageing', '基准日 − 下单日期'), ('合并结果', 'UNION ALL', '把列数相同的两段结果上下拼起来，保留重复行'),
     ('合并并去重', 'UNION', '同 UNION ALL，但会去掉重复行，慢一些')),
  [Q('`UNION` 和 `UNION ALL` 的区别是：',
     ['UNION 会去掉重复行，UNION ALL 全部保留', 'UNION ALL 会去掉重复行', 'UNION 只能合并两张表，UNION ALL 可以合并多张', '两者完全一样'], 0,
     'UNION 多做一步去重，所以更慢；确定不会有重复或者需要保留重复时用 UNION ALL。两者都要求两段查询的列数相同、类型兼容。'),
   Q('在 SQL Server 里写 `AVG(DATEDIFF(day, ship_date, delivered_date))`，结果是 2，但实际平均值是 2.6。原因和改法是：',
     ['DATEDIFF 少算了一天，改成 +1', 'DATEDIFF 返回整数，AVG 也按整数算；改成 AVG(1.0 * DATEDIFF(…))', 'AVG 会自动四舍五入，改用 SUM', '日期格式不对，先用 FORMAT 转换'], 1,
     '整数的平均值在 SQL Server 里还是整数（直接截掉小数）。乘以 1.0 变成小数再求平均。'),
   Q('`AVG(CASE WHEN lead_days <= 3 THEN 1 ELSE 0 END)` 算出来的是：',
     ['3 天内送达的票数', '平均时效天数', '3 天内送达的比例（0 到 1 之间）', '最快的一票用了几天'], 2,
     '每票按时记 1、不按时记 0，求平均就是按时的比例；乘以 100 就是百分比。'),
  ]))

units.append(case_unit('u07', 'Case 3 客户与配送（下）：自连接、再下单间隔、排名与补全月份', 'Case 3 Customers & Delivery II: Self Join, Re-order Gaps, Ranking & Filling Months', 40, '3',
  ['3.6', '3.7', '3.8', '3.9'],
  ['用 **自连接 (self join)** 找同一客户在短时间内的两张订单',
   '用 **LAG + PARTITION BY** 算相邻两条记录的间隔',
   '分清 **ROW_NUMBER / RANK / DENSE_RANK** 在并列时的结果',
   '用 **递归 CTE (recursive CTE)** 生成月份表，再 LEFT JOIN 补出 0 单的月份'],
  KW(('自连接', 'self join', '同一张表起两个别名连自己'), ('递归 CTE', 'recursive CTE', '自己引用自己、一行行往下生成数据的 CTE'),
     ('补全日期', 'date spine / calendar table', '先生成完整的日期或月份列表，再把数据连上去'),
     ('排名', 'ROW_NUMBER / RANK / DENSE_RANK', '并列时：连续编号 / 跳号 / 不跳号')),
  [Q('题 3.9 用递归 CTE 生成 6 个月，再 LEFT JOIN 订单。如果把 `COUNT(o.order_id)` 写成 `COUNT(*)`，没有订单的月份会显示：',
     ['0', 'NULL', '报错', '1'], 3,
     'LEFT JOIN 后，没有订单的月份仍有一行（订单列都是 NULL）。COUNT(*) 数行数，得 1；COUNT(o.order_id) 跳过 NULL，才得 0。'),
   Q('题 3.6 的自连接条件里，`o2.order_date > o1.order_date` 的作用是：',
     ['让查询更快', '只是排序用', '避免一张订单和自己配对，也避免同一对订单出现两次（A-B 和 B-A）', '筛掉 Cancelled 订单'], 2,
     '自连接时同一张订单会和自己配上，每一对也会正反各出现一次；要求第二张晚于第一张，两种情况都排除了。'),
   Q('订单数依次是 10、9、6、4、4、3，从多到少排。`DENSE_RANK()` 给 3 的排名是：',
     ['5', '6', '4', '3'], 0,
     'DENSE_RANK：10→1、9→2、6→3、两个 4 都是 4、3→5，并列后不跳号。RANK 会给 6，ROW_NUMBER 也是 6。'),
  ]))

for u in units:
    dump(u, COURSE, f"{u['id']}.json", n_questions=len(u['quiz']['questions']))

course = {
  'id': COURSE,
  'title': 'SQL 面试冲刺：速查 + Case Study 练习',
  'source': {'name': 'SQLite 官方文档 / Microsoft Learn T-SQL 参考（语法参考，只引用）', 'url': 'https://www.sqlite.org/lang.html'},
  'order': 18,
  'order_note': '选修，求职准备：DA / BA 岗位的 SQL 笔试前用；可以接在 sql-0 后面，也可以单独做',
  'tier': 'elective',
  'tags': ['面试'],
  'units': [{'id': u['id'], 'title': u['title'], 'en': u['en'], 'minutes': u['minutes'], 'file': f"{u['id']}.json", 'direct': True} for u in units],
}
with open(os.path.join(OUT, 'course.json'), 'w', encoding='utf-8', newline='\n') as f:
    json.dump(course, f, ensure_ascii=False, indent=2)
print('course.json 已写入；共', len(units), '节，题目', sum(len(b['items']) for u in units for b in u['blocks'] if b['type'] == 'sql-lab'), '个（含示例）')
