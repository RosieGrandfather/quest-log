/* SQL 练习块（block type = 'sql-lab'）：浏览器里的 SQLite（sql.js，从 jsDelivr 加载），手机上也能写 SQL、运行、自动判对错。
   块的字段：
     db     —— 建表 + 数据的 SQL 文件名（相对课程目录，如 "db.sql"）
     case   —— 可选，case study 的说明：{title, story, tables:[{name, desc, cols:[[列名, 说明], …]}], collapsed}，每张表自动显示前 3 行；collapsed 为真时默认收起
     items  —— 题目 / 示例：{id, title, zh, level, concept, new, q, qzh, hint, answer, explain, ordered, ss, example, setup}，可以为空（只放表说明）
               setup：可选，练习题要用到的临时表（DROP / CREATE / INSERT，要能重复运行），运行和判题前先在两个库里各执行一次
               有 answer 的是练习题（可「检查」）；只有 example 的是示例（预先填好、进页面自动运行一次）
   new：可选，阶梯练习里「本题比上一题多了什么」，显示成黄色一行
   文字里 {{表名}} 显示成表名样式，`列名` 显示成代码样式。
   草稿和做对的记录只存在本机浏览器（localStorage），不写 Firebase；学完一节仍然点页面底部的「学完了」。 */
import { escapeHTML } from '../core/html.js';

const SQLJS = 'https://cdn.jsdelivr.net/npm/sql.js@1.10.3/dist/';
let enginePromise = null;
const seedCache = {};

function loadEngine(){
  if(enginePromise) return enginePromise;
  enginePromise = new Promise((resolve, reject)=>{
    const done = ()=> window.initSqlJs({ locateFile: f => SQLJS + f }).then(resolve, reject);
    if(window.initSqlJs) return done();
    const s = document.createElement('script');
    s.src = SQLJS + 'sql-wasm.js';
    s.onload = done;
    s.onerror = ()=> reject(new Error('SQL 引擎下载失败（需要能访问 cdn.jsdelivr.net）'));
    document.head.appendChild(s);
  });
  enginePromise.catch(()=>{ enginePromise = null; });
  return enginePromise;
}
async function loadSeed(url){
  if(!seedCache[url]){
    const r = await fetch(url, {cache:'no-cache'});
    if(!r.ok) throw new Error(`读取练习数据失败（${r.status}）`);
    seedCache[url] = await r.text();
  }
  return seedCache[url];
}

const LEVEL_ZH = {Easy:'易', Medium:'中', Hard:'难', Step:'阶梯'};
let MD = s => escapeHTML(s);          // sqlLabHTML 调用时换成页面的 Markdown 渲染
const mark = s => String(s||'').replace(/\{\{(\w+)\}\}/g, '<span class="sl-tn">$1</span>');

const store = {
  get(k){ try{ return JSON.parse(localStorage.getItem('sqllab:'+k)) || {}; }catch(e){ return {}; } },
  set(k, v){ try{ localStorage.setItem('sqllab:'+k, JSON.stringify(v)); }catch(e){} },
};

function caseHTML(c, md){
  return `<details class="sl-case"${c.collapsed ? '' : ' open'}>
    <summary><span class="sl-case-title">${escapeHTML(c.title)}</span><span class="sl-case-sub">表和样例数据 · tables &amp; sample rows</span></summary>
    <div class="sl-story">${md(mark(c.story))}</div>
    <div class="sl-legend"><span class="sl-tn">table_name</span> = 表名 table · <code>column_name</code> = 列名 column</div>
    <div class="sl-tables">${c.tables.map(t=>`<div class="sl-table">
      <div class="sl-table-head"><span>${escapeHTML(t.name)}</span><span class="sl-rows" data-count="${escapeHTML(t.name)}"></span></div>
      <div class="sl-table-desc">${escapeHTML(t.desc||'')}</div>
      <dl>${t.cols.map(([k,v])=>`<dt>${escapeHTML(k)}</dt><dd>${escapeHTML(v)}</dd>`).join('')}</dl>
      <div class="sl-scroll sl-sample" data-sample="${escapeHTML(t.name)}"></div>
    </div>`).join('')}</div>
  </details>`;
}

function itemHTML(it, k, md){
  const ex = !!it.answer;
  const lvl = it.level ? `<span class="sl-lvl sl-${escapeHTML(it.level)}">${escapeHTML(it.level)} · ${LEVEL_ZH[it.level]||''}</span>` : '';
  return `<div class="sl-item${ex?'':' sl-demo'}" data-k="${k}">
    <div class="sl-head"><span class="sl-id">${escapeHTML(it.id)}</span><span class="sl-title">${escapeHTML(it.title||'')}${it.zh?` <span class="sl-zh">${escapeHTML(it.zh)}</span>`:''}</span>${lvl}<span class="sl-ok" hidden>✓ 做对了</span></div>
    ${it.concept?`<div class="sl-concept">考点 Tests：${escapeHTML(it.concept)}</div>`:''}
    ${it.new?`<div class="sl-new">本题新加 New：${escapeHTML(it.new)}</div>`:''}
    ${it.q?`<div class="sl-q">${md(mark(it.q))}</div>`:''}
    ${it.qzh?`<div class="sl-qzh">${md(mark(it.qzh))}</div>`:''}
    ${ex?`<div class="sl-exp"><div class="sl-cap">预期结果 Expected output</div><div class="sl-scroll sl-exp-body">加载中…</div></div>`:''}
    <textarea class="sl-ed" rows="${ex?6:Math.max(4,(it.example||'').split('\n').length+1)}" spellcheck="false" autocapitalize="off" autocomplete="off" autocorrect="off" wrap="off" aria-label="SQL 编辑框" placeholder="-- 在这里写 SQL\nSELECT ..."></textarea>
    <div class="sl-btns">
      <button type="button" class="btn-primary sl-run">▶ 运行</button>
      ${ex?`<button type="button" class="btn-primary sl-check">检查答案</button>
      <button type="button" class="btn-ghost sl-hint">提示</button>
      <button type="button" class="btn-ghost sl-ans">看答案</button>`
      :`<button type="button" class="btn-ghost sl-reset-ex">恢复示例</button>`}
    </div>
    <div class="sl-msg" role="status"></div>
    <div class="sl-scroll sl-res"></div>
    <div class="sl-extra"></div>
  </div>`;
}

export function sqlLabHTML(b, md){
  MD = md;
  const n = b.items.filter(it=>it.answer).length;
  return `<div class="sqllab">
    ${b.case ? caseHTML(b.case, md) : ''}
    ${b.items.map((it,k)=>itemHTML(it,k,md)).join('')}
    <div class="sl-foot"><span class="sl-status">SQL 引擎准备中…</span>${n?` · <span class="sl-tally"></span>`:''} · <button type="button" class="sl-dbreset">重置数据库</button></div>
  </div>`;
}

/* ---------- 运行与判题 ---------- */
function lastResult(db, sql){
  const r = db.exec(sql);
  return r.length ? r[r.length-1] : {columns:[], values:[]};
}
const cell = x => x === null ? '<i>NULL</i>' : escapeHTML(x);
function tableHTML(r, limit = 200){
  if(!r.columns.length) return '<div class="sl-cnt">运行成功，没有返回行 · no rows returned</div>';
  const rows = r.values.slice(0, limit);
  return `<div class="sl-cnt">${r.values.length} 行${r.values.length>limit?`（只显示前 ${limit} 行）`:''}</div><table class="sl-grid"><thead><tr>${r.columns.map(c=>`<th>${escapeHTML(c)}</th>`).join('')}</tr></thead><tbody>${rows.map(v=>`<tr>${v.map(x=>`<td${typeof x==='number'?' class="n"':''}>${cell(x)}</td>`).join('')}</tr>`).join('')}</tbody></table>`;
}
function norm(r, ordered){
  const rows = r.values.map(v=> JSON.stringify(v.map(x=> typeof x === 'number' ? Math.round(x*100)/100 : x)));
  return ordered ? rows : rows.slice().sort();
}
/* 判题：列数、行数、每行的值（数字保留 2 位小数比较）；ordered 时还要求顺序一致。返回 {ok, msg} */
export function judge(mine, ref, ordered){
  if(mine.columns.length !== ref.columns.length) return {ok:false, msg:`还不对：应该返回 ${ref.columns.length} 列，你返回了 ${mine.columns.length} 列`};
  if(mine.values.length !== ref.values.length) return {ok:false, msg:`还不对：应该有 ${ref.values.length} 行，你返回了 ${mine.values.length} 行`};
  const a = norm(mine, ordered), b = norm(ref, ordered);
  if(a.every((x,i)=> x === b[i])) return {ok:true, msg:'✓ 正确 Correct'};
  const sa = norm(mine, false), sb = norm(ref, false);
  if(sa.every((x,i)=> x === sb[i])) return {ok:false, msg:'行都对，但顺序不对：检查 ORDER BY'};
  return {ok:false, msg:'行数对了，但有些值不一样：检查筛选条件（比如 status）、JOIN 和四舍五入'};
}

function refResult(c, it){
  if(it.setup) c.ref.exec(it.setup);
  return lastResult(c.ref, it.answer);
}

export function wireSqlLab(root, course, unit){
  const boxes = root ? [...root.querySelectorAll('.sqllab')] : [];
  if(!boxes.length) return;
  const blocks = unit.blocks.filter(b=> b.type === 'sql-lab');
  const seedUrl = b => `courses/${course.path}/${b.db}`;
  const dbs = {};            // 每个数据文件一套：{seed, user, ref}
  let SQL = null;

  boxes.forEach((box, bi)=>{
    const b = blocks[bi];
    if(!b) return;
    const $ = s => box.querySelector(s);
    const status = $('.sl-status');
    const key = it => `${course.id}:${it.id}`;
    const items = [...box.querySelectorAll('.sl-item')];

    const tally = ()=>{
      const t = $('.sl-tally'); if(!t) return;
      const ex = b.items.filter(it=>it.answer);
      t.textContent = `本节做对 ${ex.filter(it=>store.get(key(it)).ok).length} / ${ex.length} 题`;
    };
    items.forEach(el=>{
      const it = b.items[+el.dataset.k];
      const saved = store.get(key(it));
      el.querySelector('.sl-ed').value = saved.draft != null ? saved.draft : (it.example || '');
      if(saved.ok) el.querySelector('.sl-ok').hidden = false;
    });
    tally();

    const ctx = ()=> dbs[b.db];
    const msg = (el, t, cls='')=>{ const m = el.querySelector('.sl-msg'); m.textContent = t; m.className = 'sl-msg ' + cls; };
    const save = (el, it, patch)=> store.set(key(it), {...store.get(key(it)), ...patch});

    function run(el, it){
      const c = ctx();
      if(!c){ msg(el, 'SQL 引擎还在加载，稍等几秒再点'); return null; }
      const sql = el.querySelector('.sl-ed').value.trim();
      save(el, it, {draft: el.querySelector('.sl-ed').value});
      if(!sql){ msg(el, '先写一条 SQL', 'bad'); return null; }
      try{
        if(it.setup) c.user.exec(it.setup);
        const r = lastResult(c.user, sql);
        el.querySelector('.sl-res').innerHTML = tableHTML(r);
        msg(el, '');
        return r;
      }catch(e){
        try{ c.user.exec('ROLLBACK'); }catch(_){}     // 语句中途报错时，撤销没结束的事务，免得之后的 BEGIN 报错
        el.querySelector('.sl-res').innerHTML = '';
        msg(el, '报错 Error：' + e.message, 'bad');
        return null;
      }
    }

    box.addEventListener('click', e=>{
      const btn = e.target.closest && e.target.closest('button');
      if(!btn) return;
      if(btn.classList.contains('sl-dbreset')){
        const c = ctx(); if(!c) return;
        c.user.close(); c.user = new SQL.Database(); c.user.run(c.seed);
        status.textContent = '数据库已恢复成原始数据 · ready';
        return;
      }
      const el = btn.closest('.sl-item'); if(!el) return;
      const it = b.items[+el.dataset.k];
      const extra = el.querySelector('.sl-extra');
      if(btn.classList.contains('sl-run')) run(el, it);
      else if(btn.classList.contains('sl-reset-ex')){ el.querySelector('.sl-ed').value = it.example || ''; save(el, it, {draft:null}); run(el, it); }
      else if(btn.classList.contains('sl-hint')){
        extra.innerHTML = `<div class="sl-note"><b>提示 Hint：</b>${escapeHTML(it.hint||'')}</div>${it.ss?`<div class="sl-note sl-ss"><b>SQL Server：</b>${escapeHTML(it.ss)}</div>`:''}`;
      }else if(btn.classList.contains('sl-ans')){
        extra.innerHTML = `<div class="sl-cap">参考答案 Reference answer（SQLite 写法）</div><pre><code>${escapeHTML(it.answer)}</code></pre>${it.explain?`<div class="sl-note">${MD(it.explain)}</div>`:''}${it.ss?`<div class="sl-note sl-ss"><b>SQL Server：</b>${escapeHTML(it.ss)}</div>`:''}<button type="button" class="btn-ghost sl-load">把答案放进编辑框</button>`;
      }else if(btn.classList.contains('sl-load')){
        el.querySelector('.sl-ed').value = it.answer; save(el, it, {draft: it.answer});
      }else if(btn.classList.contains('sl-check')){
        const r = run(el, it); if(!r) return;
        const v = judge(r, refResult(ctx(), it), !!it.ordered);
        msg(el, v.msg, v.ok ? 'ok' : 'bad');
        if(v.ok){
          save(el, it, {ok:true});
          el.querySelector('.sl-ok').hidden = false;
          tally();
          extra.innerHTML = `${it.explain?`<div class="sl-note">${MD(it.explain)}</div>`:''}${it.ss?`<div class="sl-note sl-ss"><b>SQL Server：</b>${escapeHTML(it.ss)}</div>`:''}`;
        }
      }
    });
    box.addEventListener('keydown', e=>{
      const ta = e.target.closest && e.target.closest('.sl-ed');
      if(!ta) return;
      const el = ta.closest('.sl-item'), it = b.items[+el.dataset.k];
      if((e.ctrlKey || e.metaKey) && e.key === 'Enter'){ e.preventDefault(); run(el, it); }
      else if(e.key === 'Tab' && !e.shiftKey){ e.preventDefault(); ta.setRangeText('  ', ta.selectionStart, ta.selectionEnd, 'end'); }
    });
    box.addEventListener('input', e=>{
      const ta = e.target.closest && e.target.closest('.sl-ed');
      if(!ta) return;
      const el = ta.closest('.sl-item'), it = b.items[+el.dataset.k];
      clearTimeout(ta._t); ta._t = setTimeout(()=> save(el, it, {draft: ta.value}), 400);
    });

    /* 引擎和数据就绪后：填样例表、预期结果，示例自动运行一次 */
    Promise.all([loadEngine(), loadSeed(seedUrl(b))]).then(([S, seed])=>{
      SQL = S;
      if(!dbs[b.db]){
        const user = new S.Database(); user.run(seed);
        const ref = new S.Database(); ref.run(seed);
        dbs[b.db] = {seed, user, ref};
      }
      const c = dbs[b.db];
      status.textContent = 'SQL 引擎就绪 · SQLite';
      box.querySelectorAll('.sl-sample').forEach(d=>{
        const t = d.dataset.sample;
        try{
          d.innerHTML = tableHTML(lastResult(c.ref, `SELECT * FROM ${t} LIMIT 3`)).replace(/^<div class="sl-cnt">.*?<\/div>/, '');
          const n = c.ref.exec(`SELECT COUNT(*) FROM ${t}`)[0].values[0][0];
          const cnt = box.querySelector(`.sl-rows[data-count="${t}"]`); if(cnt) cnt.textContent = `共 ${n} 行 · 显示前 3 行`;
        }catch(e){ d.textContent = ''; }
      });
      items.forEach(el=>{
        const it = b.items[+el.dataset.k];
        if(it.answer){
          let r;
          try{ r = refResult(c, it); }catch(e){ el.querySelector('.sl-exp-body').textContent = '（参考答案运行出错：' + e.message + '）'; return; }
          el.querySelector('.sl-exp-body').innerHTML =
            `<div class="sl-cnt">共 ${r.values.length} 行，显示前 2 行 · ${it.ordered?'顺序要一致 order matters':'顺序不限 any order'}</div>` +
            tableHTML({columns:r.columns, values:r.values.slice(0,2)}).replace(/^<div class="sl-cnt">.*?<\/div>/, '');
        }else if(el.querySelector('.sl-ed').value.trim()) run(el, it);
      });
    }).catch(e=>{
      status.textContent = e.message;
      box.querySelectorAll('.sl-exp-body').forEach(d=> d.textContent = '（引擎没加载成功，刷新页面再试）');
    });
  });
}
