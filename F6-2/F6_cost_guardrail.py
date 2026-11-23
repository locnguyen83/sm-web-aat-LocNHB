"""Lab F6-2 – đo cost per task trên 2 model + guardrail ngân sách/rate limit/backoff (SM-WEB).
Điền đơn giá theo BẢNG GIÁ TRẢ PHÍ công khai của từng model (ghi URL + ngày tra) – kể cả khi đang dùng free tier.
Chấm chất lượng output bằng rubric F6-1 (05b_Tai_lieu_bo_sung.md) và ghi vào 08_Templates/F6_Model_Quality_Cost.csv.

Thay đổi so với mẫu 10_Starter_Kit/common/F6_cost_guardrail.py (LocNHB, 2026-11-23):
  1. Task = chuỗi F2-3 của học viên (PR-F2-01/02/03 v1.1, F2_prompt_chain.run_chain) trên
     f2_fixtures/fixture_srs_cart_checkout.md, thay cho prompt chung TASK của mẫu (lab F6-2: "chuỗi prompt F2-3 của chính học viên").
     Cost per task = tổng chi phí 3 lần gọi của 1 lần chạy chuỗi.
  2. Đơn giá thật (Standard, Paid tier) + URL + ngày tra, thay đơn giá ví dụ.
  3. Ngân sách mỗi model 20_000 -> 40_000 token: 1 task F2-3 v1.1 tốn ~8.4-10.4K token, 20_000 dừng giữa task 3.
  4. Giới hạn nhịp gọi theo RPM free tier (min_interval_s): A 5 RPM -> 13 s, B 15 RPM -> 4 s.
  5. Chấm rubric F6-1 + quy tắc chọn model, ghi F6_Model_Quality_Cost.csv (cột theo template 08_Templates).
  6. Ghi mọi lần gọi API kể cả lần lỗi bị retry (f6_attempts.csv) – không ghi key.
  7. Thêm phần thử backoff khi gặp 429 (mô phỏng 3 lần 429, lần 4 gọi thật).
  8. Chạy từng phần: python F6_cost_guardrail.py [cost|guardrail|backoff]; không tham số = cả 3 (như mẫu).
Cần trong cùng thư mục: llm_client.py, F2_prompt_chain.py (F2-3), f2_fixtures/ (fixture + tc_condition.schema.json).
Biến môi trường: GEMINI_API_KEY, LLM_MODEL_A, LLM_MODEL_B, LLM_MODEL (model cho phần guardrail), PROMPT_VERSION=v1.1.
"""
import contextlib, csv, datetime as dt, io, json, os, sys, time
import pandas as pd
from llm_client import LLM, Budget, BudgetExceeded

# ĐƠN GIÁ THẬT (USD / 1M token vào, ra) – Standard, Paid tier; tra ngày PRICE_DATE tại PRICE_URL
PRICE_URL = "https://aistudio.google.com/docs/pricing"   # ai.google.dev/gemini-api/docs/pricing chuyển hướng về đây
PRICE_DATE = "2026-11-23"
PRICE_TABLE = {
    "gemini-3.6-flash": (0.75, 3.75),        # giá đến 31/12/2026
    "gemini-3.1-flash-lite": (0.25, 1.50),   # text / image / video
}
RPM_INTERVAL = {"gemini-3.6-flash": 13.0, "gemini-3.1-flash-lite": 4.0}   # free tier 5 RPM / 15 RPM (AI Studio > Rate limit)
MODEL_A = os.getenv("LLM_MODEL_A", "gemini-3.6-flash")
MODEL_B = os.getenv("LLM_MODEL_B", "gemini-3.1-flash-lite")
MODELS = {m: PRICE_TABLE[m] for m in (MODEL_A, MODEL_B)}
BUDGET_PER_MODEL = 40_000
FIXTURE = "fixture_srs_cart_checkout.md"
VN = dt.timezone(dt.timedelta(hours=7))
KEY = os.getenv("GEMINI_API_KEY", "")


def log_attempts(llm, path):
    """Ghi MỌI lần gọi API (kể cả lần lỗi 429/5xx bị retry) – bằng chứng rate limit/backoff. Không ghi key."""
    orig = llm.client.chat.completions.create
    def wrapped(*a, **k):
        t0 = time.time(); row = [dt.datetime.now(VN).isoformat(timespec="milliseconds"), llm.model]
        try:
            r = orig(*a, **k); row += ["OK", round(time.time() - t0, 1), ""]; return r
        except Exception as e:
            row += ["ERROR", round(time.time() - t0, 1), (str(e).replace(KEY, "***") if KEY else str(e))[:160]]; raise
        finally:
            new = not os.path.exists(path)
            with open(path, "a", newline="", encoding="utf-8") as fh:
                w = csv.writer(fh)
                if new: w.writerow(["time_vn", "model", "status", "seconds", "error"])
                w.writerow(row)
    llm.client.chat.completions.create = wrapped


def part_cost():
    import F2_prompt_chain as f2                      # chuỗi F2-3 của học viên (prompt + validate)
    results = {}
    for model, (pin, pout) in MODELS.items():
        log = f"f6_calls_{model.replace('/', '_')}.csv"
        llm = LLM(model=model, budget=Budget(max_tokens=BUDGET_PER_MODEL), price_in_per_m=pin, price_out_per_m=pout,
                  log_file=log, min_interval_s=RPM_INTERVAL.get(model, 4.0))
        log_attempts(llm, "f6_attempts.csv")
        f2.llm = llm
        results[model] = []
        for i in range(1, 4):                           # 3 lần = 3 task, lấy trung bình
            start = len(pd.read_csv(log)) if os.path.exists(log) else 0
            try:
                r = f2.run_chain(FIXTURE, f"{model.replace('/', '_')}-run{i}")
            except BudgetExceeded as e:
                print("Guardrail dừng đúng:", e); r = {"error": str(e)}
            except Exception as e:
                r = {"error": (str(e).replace(KEY, "***") if KEY else str(e))[:200]}; print(model, f"run{i} lỗi:", r["error"])
            calls = pd.read_csv(log).iloc[start:] if os.path.exists(log) else pd.DataFrame()
            r.update(run=i, calls=len(calls),
                     tokens_in=int(calls.tokens_in.sum()) if len(calls) else 0,
                     tokens_out=int(calls.tokens_out.sum()) if len(calls) else 0,
                     cost_usd=round(float(calls.cost_usd_equiv.sum()), 6) if len(calls) else 0.0)
            results[model].append(r)
            if r.get("error", "").startswith("Vượt ngân sách"): break
        print(model, "| token đã dùng:", llm.budget.used, "/", BUDGET_PER_MODEL)
    json.dump(results, open("f6_results.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    score(results, len(f2.VALID_IDS))


def score(results, n_req):
    """Rubric F6-1 (05b): schema 25, coverage 40, hallucination 25, tái lập 10; quy tắc chọn model."""
    def s_cov(p): return 40 if p >= 90 else 32 if p >= 80 else 24 if p >= 70 else 12 if p >= 60 else 0
    rows, summary = [], {}
    for model, res in results.items():
        pin, pout = MODELS[model]
        sets = [set(r.get("req_covered", [])) for r in res]
        diff = max((len(a ^ b) for i, a in enumerate(sets) for b in sets[i + 1:]), default=0)
        s_rep = 10 if diff <= 1 else 5 if diff == 2 else 0
        for r in res:
            valid = "error" not in r and r.get("schema_errors", 1) == 0 and r.get("n_conditions", 0) > 0
            cov = round(len(r.get("req_covered", [])) / n_req * 100, 1)
            hall = len(r.get("suspected_hallucination", []))
            s_sch, s_c, s_hal = (25 if valid else 0), s_cov(cov), max(0, 25 - 5 * hall)
            total = s_sch + s_c + s_hal + s_rep
            rows.append({"model": model, "run": r["run"], "prompt_id_version": "PR-F2-01/02/03 v1.1 (chuoi F2-3)",
                "tokens_in": r["tokens_in"], "tokens_out": r["tokens_out"],
                "price_in_usd_per_1M": pin, "price_out_usd_per_1M": pout,
                "price_source_url": PRICE_URL, "price_checked_date": PRICE_DATE, "cost_usd_per_task": r["cost_usd"],
                "schema_valid_pct": 100 if valid else 0, "score_schema(25)": s_sch,
                "coverage_pct": cov, "score_coverage(40)": s_c,
                "hallucination_count": hall, "score_hallucination(25)": s_hal,
                "reproducibility_req_diff": diff, "score_reproducibility(10)": s_rep,
                "quality_total(100)": total, "passes_quality_threshold_75(Y/N)": "Y" if total >= 75 else "N",
                "selected(Y/N)": "", "reason": ""})
        mine = [x for x in rows if x["model"] == model]
        summary[model] = {"quality": sum(x["quality_total(100)"] for x in mine) / len(mine),
                          "cost": sum(x["cost_usd_per_task"] for x in mine) / len(mine)}
    # Quy tắc chọn: loại < 75; chọn cost thấp nhất; nếu chênh cost < 20% thì chọn điểm chất lượng cao hơn
    ok = {m: s for m, s in summary.items() if s["quality"] >= 75}
    pick = None
    if ok:
        pick = cheap = min(ok, key=lambda m: ok[m]["cost"])
        for m, s in ok.items():
            if m != cheap and (s["cost"] - ok[cheap]["cost"]) / s["cost"] < 0.20 and s["quality"] > ok[cheap]["quality"]:
                pick = m
    for x in rows:
        s = summary[x["model"]]
        x["selected(Y/N)"] = "Y" if x["model"] == pick else "N"
        x["reason"] = (f"TB chat luong {s['quality']:.1f}, TB cost/task {s['cost']:.6f} USD; "
                       + ("dat nguong 75" if s["quality"] >= 75 else "khong dat nguong 75")
                       + ("; duoc chon theo quy tac F6-1" if x["model"] == pick else "")
                       + "; coverage = % REQ phu (proxy, benchmark do trainer giu); hallucination = suspected_hallucination cua F2_prompt_chain.evaluate")
    cols = list(rows[0].keys())
    pd.DataFrame(rows)[cols].to_csv("F6_Model_Quality_Cost.csv", index=False, encoding="utf-8-sig")
    print("\nModel được chọn:", pick)
    for m, s in summary.items():
        print(f"{m} cost per task (USD quy đổi): {s['cost']:.6f} | chất lượng TB: {s['quality']:.1f}")


def part_guardrail():
    # Thử guardrail: ngân sách rất nhỏ phải dừng (giữ nguyên mẫu; thêm ghi log ra file)
    tiny = LLM(budget=Budget(max_tokens=500), log_file="f6_guardrail_test.csv")
    log_attempts(tiny, "f6_attempts.csv")
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        print("Bắt đầu", dt.datetime.now(VN).isoformat(timespec="seconds"), "| model", tiny.model,
              "| ngân sách 500 token, cảnh báo 80%, dừng 100%")
        try:
            for i in range(10):
                tiny.chat("Sinh 5 test condition (JSON) cho yêu cầu: số lượng mỗi sản phẩm trong giỏ từ 1 đến 10.", max_tokens=400)
                print(f"lần gọi {i + 1}: đã dùng {tiny.budget.used}/{tiny.budget.max} token")
        except BudgetExceeded as e:
            print("Guardrail dừng đúng:", e)
    open("f6_guardrail_log.txt", "w", encoding="utf-8").write(buf.getvalue())
    print(buf.getvalue())


def part_backoff():
    # Backoff khi gặp 429: mô phỏng 3 lần 429, lần 4 gọi thật -> llm_client chờ 2^i + random giây rồi thử lại
    bo = LLM(model=MODEL_B, budget=Budget(max_tokens=5_000), log_file="f6_backoff_calls.csv", min_interval_s=0)
    real, state = bo.client.chat.completions.create, {"n": 0}
    def flaky(*a, **k):
        state["n"] += 1
        if state["n"] <= 3:
            raise Exception(f"Error code: 429 - RESOURCE_EXHAUSTED (mô phỏng lần {state['n']})")
        return real(*a, **k)
    bo.client.chat.completions.create = flaky
    if os.path.exists("f6_backoff_attempts.csv"): os.remove("f6_backoff_attempts.csv")
    log_attempts(bo, "f6_backoff_attempts.csv")
    t0 = time.time()
    out = bo.chat("Trả lời đúng một từ: OK", max_tokens=20, reasoning_effort="none")
    att = pd.read_csv("f6_backoff_attempts.csv")
    att["gap_s_from_prev"] = pd.to_datetime(att.time_vn).diff().dt.total_seconds().round(2)
    txt = (att.to_string(index=False) + f"\n\nKết quả sau backoff: {out!r} | tổng {time.time() - t0:.1f}s | "
           "llm_client: thử tối đa 5 lần, chờ 2^i + random(0-1) giây giữa các lần (1, 2, 4 ... giây)")
    open("f6_backoff_log.txt", "w", encoding="utf-8").write(txt)
    print(txt)


if __name__ == "__main__":
    parts = sys.argv[1:] or ["cost", "guardrail", "backoff"]
    print("Model:", MODELS, "| giá tra:", PRICE_URL, PRICE_DATE, "| phần chạy:", parts)
    for p in parts:
        {"cost": part_cost, "guardrail": part_guardrail, "backoff": part_backoff}[p]()
