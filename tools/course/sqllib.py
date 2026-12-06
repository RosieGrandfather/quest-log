"""sql-0 共用：练习数据库、可运行 SQL 块（sql-lab）、答案位置调整、参考资料

2026-12-07 起，sql-0 的代码块从「Python + sqlite3 + q() 辅助函数」改成 sql-lab 块（js/study/sqllab.js）：
页面里直接写 SQL、点运行，结果显示成表格；练习题可以「检查答案」自动判对错。
  lab(('标题', 'SQL'), …)                   → 示例块：进页面自动按顺序运行一次，可以改了再跑
  ex(题号, 标题, 题目, 参考答案, …)          → 练习块：有「检查答案」，按列数、行数、每行的值判题
  在讲义文字里用 + lab(...) + 拼进去，save() 时把文字块在这些位置切开，换成 sql-lab 块
练习数据库写在 DB_SQL，save() 时写到 courses/sql-0/db.sql；同一页面里所有示例共用一个数据库（按顺序运行），
所以会改数据的示例要写成可以重复运行的样子（DROP TABLE IF EXISTS / BEGIN … ROLLBACK / 自带数据的 CTE）。
"""
import os, re
from unitlib import *

def retarget(unit, target):
    for q, t in zip(unit["quiz"]["questions"], target):
        q["options"][q["answer"]], q["options"][t] = q["options"][t], q["options"][q["answer"]]
        q["answer"] = t

# 练习数据库：一家卖血压计、体温计的小公司（自己编的演示数据，故意埋了孤儿记录和 NULL）
DB_SQL = """CREATE TABLE customers(cust_id INTEGER PRIMARY KEY, name TEXT, country TEXT);
CREATE TABLE products(sku TEXT PRIMARY KEY, name TEXT, category TEXT, unit_cost REAL);
CREATE TABLE orders(order_id INTEGER PRIMARY KEY, cust_id INTEGER, order_date TEXT, status TEXT);
CREATE TABLE order_lines(order_id INTEGER, line_no INTEGER, sku TEXT, qty INTEGER, unit_price REAL);
CREATE TABLE inventory(sku TEXT, warehouse TEXT, on_hand INTEGER, stock_status TEXT);
INSERT INTO customers VALUES (1,'Alpha Pharmacy','SG'),(2,'Beta Clinic','SG'),(3,'Gamma Trading','MY'),
  (4,'Delta Retail','MY'),(5,'Echo Health','SG'),(6,'Foxtrot Store',NULL);
INSERT INTO products VALUES ('BP100','Arm BP Monitor','BP',30.0),('BP200','Wrist BP Monitor','BP',22.0),
  ('TH10','Thermometer','TEMP',4.0),('NB50','Nebulizer','NEB',35.0),('MS01','Massager','PAIN',18.0),('OLD9','Old Model','BP',10.0);
INSERT INTO orders VALUES (101,1,'2026-09-01','SHIPPED'),(102,1,'2026-09-03','SHIPPED'),(103,2,'2026-09-03','OPEN'),
  (104,3,'2026-09-05','SHIPPED'),(105,3,'2026-09-12','CANCELLED'),(106,4,'2026-09-15','OPEN'),
  (107,5,'2026-09-20','SHIPPED'),(108,2,'2026-09-22','SHIPPED'),(109,9,'2026-09-25','OPEN');
INSERT INTO order_lines VALUES (101,1,'BP100',10,55.0),(101,2,'TH10',50,9.0),(102,1,'BP200',20,40.0),
  (103,1,'NB50',5,70.0),(104,1,'BP100',8,56.0),(104,2,'MS01',10,35.0),(105,1,'TH10',100,9.0),
  (106,1,'BP200',15,41.0),(106,2,'TH10',30,9.5),(107,1,'NB50',10,69.0),(107,2,'BP100',12,55.0),
  (108,1,'MS01',6,36.0),(108,2,'XX99',2,10.0),(109,1,'BP100',4,55.0);
INSERT INTO inventory VALUES ('BP100','SG-WH',120,'AVAIL'),('BP100','SG-WH',30,'QUAR'),('BP200','SG-WH',200,'AVAIL'),
  ('TH10','SG-WH',500,'AVAIL'),('NB50','MY-WH',40,'AVAIL'),('MS01','MY-WH',0,'AVAIL'),
  ('BP200','MY-WH',25,'QUAR'),('OLD9','SG-WH',15,'AVAIL');
"""

TABLES = [
 {"name": "customers", "desc": "客户主数据", "cols": [["cust_id", "客户编号，主键"], ["name", "客户名"], ["country", "国家：SG / MY，可能为空"]]},
 {"name": "products", "desc": "产品主数据", "cols": [["sku", "产品编号，主键"], ["name", "产品名"], ["category", "类别：BP / TEMP / NEB / PAIN"], ["unit_cost", "单位成本"]]},
 {"name": "orders", "desc": "订单抬头，一张订单一行", "cols": [["order_id", "订单号，主键"], ["cust_id", "→ customers.cust_id"], ["order_date", "下单日期，文本 'YYYY-MM-DD'"], ["status", "SHIPPED / OPEN / CANCELLED"]]},
 {"name": "order_lines", "desc": "订单明细，一张订单里的每个产品一行", "cols": [["order_id", "→ orders.order_id"], ["line_no", "行号"], ["sku", "→ products.sku"], ["qty", "数量"], ["unit_price", "成交单价"]]},
 {"name": "inventory", "desc": "库存，一个 SKU 在一个仓库的一种状态一行", "cols": [["sku", "→ products.sku"], ["warehouse", "SG-WH / MY-WH"], ["on_hand", "数量"], ["stock_status", "AVAIL 可用 / QUAR 隔离"]]},
]

def schema_block(open_=False):
    """练习库说明：每张表的列和前 3 行（第 1 节展开，其余各节默认收起）"""
    return {"type": "sql-lab", "db": "db.sql", "items": [],
            "case": {"title": "练习数据库（5 张表）", "collapsed": not open_,
                     "story": "一家卖血压计、体温计的小公司，客户、产品、订单、订单明细、库存都是自己编的演示数据（故意埋了几处数据问题，课里会一个个查出来）。页面里的数据库是 **SQLite**，和 Oracle、SQL Server 的不同写法在第 8 节对照。\n\n下面每个虚线框都是可以运行的例子：进页面会按顺序自动跑一次，可以直接改了再点「▶ 运行」，改乱了点「恢复示例」；每个框只显示**最后一条语句**的结果。会改数据的例子改乱了，点本页最下面的「重置数据库」。",
                     "tables": TABLES}}

_LABS, _N = {}, [0]
def _key(block):
    _N[0] += 1
    k = f"@@LAB{_N[0]}@@"
    _LABS[k] = block
    return f"\n\n{k}\n\n"

def lab(*items):
    """示例块。每项是 (标题, SQL)；一条 SQL 一项，页面上只显示每项最后一条语句的结果"""
    return _key({"type": "sql-lab", "db": "db.sql", "items": [{"title": t, "example": s.strip("\n")} for t, s in items]})

def ex(no, title, q, answer, hint="", explain="", ordered=False, ss="", setup=""):
    """练习题块：页面上有「检查答案」。setup：练习要用到的临时表（可重复运行），判题和运行前先执行"""
    it = {"id": f"练习 {no}", "title": title, "q": q, "answer": answer.strip("\n"), "hint": hint}
    if setup: it["setup"] = setup.strip("\n")
    if explain: it["explain"] = explain
    if ordered: it["ordered"] = True
    if ss: it["ss"] = ss
    return _key({"type": "sql-lab", "db": "db.sql", "items": [it]})

def _expand(unit, n):
    blocks, k = [], 0
    for b in unit["blocks"]:
        if b["type"] != "text" or "@@LAB" not in b["md"]:
            blocks.append(b); continue
        for part in re.split(r"(@@LAB\d+@@)", b["md"]):
            if part.startswith("@@LAB"):
                lb = _LABS[part]
                for it in lb["items"]:
                    if "id" not in it:
                        k += 1; it["id"] = f"{n}.{k}"
                blocks.append(lb)
            elif part.strip():
                blocks.append({"type": "text", "md": part.strip("\n")})
    unit["blocks"] = blocks

def save(unit, filename, n_questions=5):
    n = int(unit["id"][1:])
    _expand(unit, n)
    unit["blocks"].insert(0, schema_block(open_=(n == 1)))
    out = os.path.join(COURSES, "sql-0", "db.sql")
    with open(out, "w", encoding="utf-8", newline="\n") as f: f.write(DB_SQL)
    dump(unit, "sql-0", filename, n_questions=n_questions)

SQLITE_DOC = {"title": "SQLite 官方文档：SQL 语法与窗口函数", "url": "https://www.sqlite.org/lang.html", "note": "本课程练习用的 SQLite 的语法说明；Oracle 和 SQL Server 的写法在第 8 节对照"}
ORACLE_SQL_REF = {"title": "Oracle 官方文档：Database SQL Language Reference", "url": "https://docs.oracle.com/en/database/oracle/oracle-database/19/sqlrf/", "note": "Oracle 方言以这份官方文档为准（19c 版本）"}
TSQL_REF = {"title": "Microsoft Learn：Transact-SQL 参考", "url": "https://learn.microsoft.com/en-us/sql/t-sql/language-reference", "note": "SQL Server 方言以这份官方文档为准"}
