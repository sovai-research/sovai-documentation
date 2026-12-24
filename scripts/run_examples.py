"""Run every docs page's ```python blocks against the live API, in order, like a notebook.

Each page runs in its own interpreter and empty folder, with a time and memory limit.
Plots count as drawn without opening a window (fig.show, IPython display and Dash
apps are stubbed). Login lines (sov.token_auth/basic_auth/read_key) and !/%/pip lines
are skipped; the key comes from SOVAI_ENV_FILE instead (default: .env).

usage:
    python scripts/run_examples.py [filter] [--workers 3] [--out examples.jsonl]

Run it with the Python that has `sovai[full]` installed (Python 3.11+). Each block is
written to the output as one JSON line with ok, error, seconds and what it drew; a
summary per page is printed at the end. Signatures (a `def` or `class` line without a body)
are not run. A line that names a method without its brackets is an error. A block with the
comment `# New in 0.3.0` is skipped on a release that does not have it yet. MAXGB (default 9)
and PAGE_TIMEOUT (default 1800 s) set the per-page limits.
"""
import argparse, ast, contextlib, glob, html, inspect, io, json, os, re, shutil, subprocess, sys, tempfile, textwrap, threading, time, traceback, warnings
from concurrent.futures import ThreadPoolExecutor

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKIP = re.compile(r"^\s*([!%]|pip |sov\.(token_auth|basic_auth|read_key)\()")


NEW = "# New in 0.3.0"


# A fence, or the HTML that GitBook writes for a block with a footnote or a marked word.
CODE = re.compile(r'```(?:python|py)\s*\n(.*?)```|<pre class="language-python"[^>]*><code[^>]*>(.*?)</code></pre>', re.S)


def code_blocks(text):
    return [fence or html.unescape(re.sub(r"<[^>]+>", "", marked)) for fence, marked in CODE.findall(text)]


def not_an_example(block, sov):
    """True for a bare signature, and for a call the installed release does not have yet."""
    if NEW in block and not hasattr(sov, "seid"):
        return True
    if not re.match(r"\s*(@\w+[^\n]*\n\s*)*(async def|def|class)\s", block):
        return False
    try:
        compile(block, "signature", "exec")
    except SyntaxError:
        return True
    return False


def run_block(code, name, scope):
    """Run a block. A line that only names a method (`filing.balance_sheet`) shows the reader no result, so it is an error."""
    for node in ast.parse(code, name).body:
        if not isinstance(node, ast.Expr):
            exec(compile(ast.Module([node], []), name, "exec"), scope)
        elif inspect.ismethod(eval(compile(ast.Expression(node.value), name, "eval"), scope)):
            raise TypeError(f"line {node.lineno} is a method without its brackets")


def run_page(page, out, env_file):
    """Child process: run one page's blocks in one namespace and append a JSON line per block."""
    warnings.filterwarnings("ignore")
    os.environ["MPLBACKEND"] = "Agg"
    blocks = code_blocks(open(page).read())
    state = {"shown": 0, "displayed": [], "dash": 0}
    import plotly.basedatatypes as bdt
    bdt.BaseFigure.show = lambda self, *a, **k: state.__setitem__("shown", state["shown"] + 1)
    with contextlib.suppress(Exception):
        import IPython.display as ipd
        ipd.display = lambda *o, **k: state["displayed"].extend(type(x).__name__ for x in o)
    with contextlib.suppress(Exception):
        import dash
        dash.Dash.run = dash.Dash.run_server = lambda self, *a, **k: state.__setitem__("dash", state["dash"] + 1)
    with contextlib.suppress(Exception):
        import matplotlib.pyplot as plt
        plt.show = lambda *a, **k: None
    with contextlib.redirect_stdout(io.StringIO()):
        import sovai as sov
        sov.read_key(env_file)
    g = {"__name__": "__main__", "sov": sov}
    for i, b in enumerate(blocks):
        if not_an_example(b, sov):
            continue
        code = textwrap.dedent("\n".join(l for l in b.splitlines() if not SKIP.match(l)))
        r = {"page": os.path.relpath(page, ROOT), "block": i, "code": code.strip()[:300]}
        before = (state["shown"], len(state["displayed"]), state["dash"])
        t0, buf = time.time(), io.StringIO()
        try:
            with contextlib.redirect_stdout(buf):
                run_block(code, f"{os.path.basename(page)}#{i}", g)
            r["ok"] = True
        except BaseException as e:  # a docs block may raise anything, SystemExit included
            r["ok"], r["error"] = False, f"{type(e).__name__}: {str(e)[:300]}"
            r["where"] = [f"{f.filename.split('/sovai/')[-1]}:{f.lineno} {f.name}" for f in traceback.extract_tb(e.__traceback__)[-3:]]
        r["s"] = round(time.time() - t0, 1)
        r["shown"], r["displayed"], r["dash"] = state["shown"] - before[0], state["displayed"][before[1]:], state["dash"] - before[2]
        with open(out, "a") as f:
            f.write(json.dumps(r, default=str) + "\n")


def rss_gb(pid):
    try:
        for line in open(f"/proc/{pid}/status"):
            if line.startswith("VmRSS:"):
                return int(line.split()[1]) / 1e6
    except OSError:
        pass
    return 0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("filter", nargs="?", default="", help="only pages whose path contains this")
    ap.add_argument("--workers", type=int, default=3)
    ap.add_argument("--out", default="examples.jsonl")
    ap.add_argument("--one", help=argparse.SUPPRESS)
    a = ap.parse_args()
    out, env_file = os.path.abspath(a.out), os.path.abspath(os.environ.get("SOVAI_ENV_FILE", ".env"))
    if a.one:
        return run_page(a.one, out, env_file)
    pages = sorted(p for p in glob.glob(os.path.join(ROOT, "**", "*.md"), recursive=True)
                   if a.filter in p and CODE.search(t := open(p).read())
                   and (re.search(r"sov\.|from sovai", t) or f"{os.sep}api-reference{os.sep}" not in p))  # most API pages hold signatures only
    timeout, maxgb, lock = int(os.environ.get("PAGE_TIMEOUT", "1800")), float(os.environ.get("MAXGB", "9")), threading.Lock()
    open(out, "w").close()

    def run(p):
        d = tempfile.mkdtemp(prefix="docs-example-")
        proc = subprocess.Popen([sys.executable, os.path.abspath(__file__), "--one", p, "--out", out], cwd=d,
                                stdout=subprocess.DEVNULL, stderr=subprocess.PIPE, text=True,
                                env={**os.environ, "SOVAI_ENV_FILE": env_file})
        t0, peak, why = time.time(), 0.0, None
        while proc.poll() is None:
            peak = max(peak, rss_gb(proc.pid))
            if peak > maxgb or time.time() - t0 > timeout:
                why = f"killed: over {maxgb} GB" if peak > maxgb else f"killed: over {timeout} s"
                proc.kill()
            time.sleep(0.5)
        err = proc.stderr.read()[-300:]
        with lock:
            with open(out, "a") as f:
                f.write(json.dumps({"page": os.path.relpath(p, ROOT), "done": True, "rc": proc.returncode, "why": why,
                                    "peak_gb": round(peak, 1), "s": round(time.time() - t0), "stderr": err if proc.returncode else ""}) + "\n")
        shutil.rmtree(d, ignore_errors=True)

    print(len(pages), "pages", flush=True)
    with ThreadPoolExecutor(a.workers) as ex:
        list(ex.map(run, pages))
    rows = [json.loads(l) for l in open(out)]
    failed = 0
    for page in sorted({r["page"] for r in rows}):
        blocks = [r for r in rows if r["page"] == page and "block" in r]
        done = next((r for r in rows if r["page"] == page and r.get("done")), {})
        bad = [r for r in blocks if not r["ok"]]
        failed += len(bad) + bool(done.get("why"))
        print(f"{page:<70} {len(blocks) - len(bad)}/{len(blocks)} ok  {done.get('s', '?')} s  {done.get('peak_gb', '?')} GB  {done.get('why') or ''}")
        for r in bad:
            print(f"    block {r['block']}: {r['error'][:160]}")
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
