#!/usr/bin/env python3
"""
Local Judge & Static Server for IT3011 DSA Study Hub (C / C++).
Zero external dependencies — uses Python 3 stdlib + local gcc / g++ (or clang).
Run: python3 judge_server.py   (Windows: python judge_server.py)
"""
import argparse
import http.server
import json
import os
import shutil
import socketserver
import subprocess
import tempfile
import time
from functools import partial

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MAX_CODE_BYTES = 128 * 1024
MAX_TESTS = 40


def normalize_output(text: str) -> str:
    lines = (text or "").replace("\r\n", "\n").split("\n")
    stripped = [line.rstrip() for line in lines]
    return "\n".join(stripped).rstrip("\n")


def judge_submission(payload: dict) -> dict:
    language = payload.get("language", "cpp")
    code = payload.get("code", "")
    tests = payload.get("tests", [])
    time_limit_ms = min(max(int(payload.get("timeLimitMs", 2000)), 200), 10000)
    time_limit_sec = time_limit_ms / 1000.0

    if not isinstance(code, str) or len(code.encode("utf-8")) > MAX_CODE_BYTES:
        return {"verdict": "CE", "compileError": "Mã nguồn không hợp lệ hoặc vượt quá 128KB.", "results": []}
    if not isinstance(tests, list) or len(tests) == 0 or len(tests) > MAX_TESTS:
        return {"verdict": "RE", "compileError": "Danh sách test case không hợp lệ.", "results": []}

    with tempfile.TemporaryDirectory(prefix="it3011_judge_") as tmpdir:
        run_cmd = None
        if language == "c":
            compiler = shutil.which("gcc") or shutil.which("clang")
            if not compiler:
                return {
                    "verdict": "CE",
                    "compileError": (
                        "Không tìm thấy trình biên dịch C (gcc/clang) trên máy.\n"
                        "- Windows: cài MinGW-w64 / MSYS2 và thêm vào PATH.\n"
                        "- macOS: chạy lệnh xcode-select --install\n"
                        "- Linux (Ubuntu/Debian): chạy lệnh sudo apt install build-essential"
                    ),
                    "results": [],
                }
            src = os.path.join(tmpdir, "main.c")
            exe = os.path.join(tmpdir, "main.exe" if os.name == "nt" else "main")
            with open(src, "w", encoding="utf-8") as f:
                f.write(code)
            comp = subprocess.run(
                [compiler, "-O2", "-std=c11", src, "-lm", "-o", exe],
                capture_output=True, text=True, timeout=12
            )
            if comp.returncode != 0:
                return {"verdict": "CE", "compileError": comp.stderr or comp.stdout, "results": []}
            run_cmd = [exe]
        elif language == "cpp":
            compiler = shutil.which("g++") or shutil.which("clang++")
            if not compiler:
                return {
                    "verdict": "CE",
                    "compileError": (
                        "Không tìm thấy trình biên dịch C++ (g++/clang++) trên máy.\n"
                        "- Windows: cài MinGW-w64 / MSYS2 và thêm vào PATH.\n"
                        "- macOS: chạy lệnh xcode-select --install\n"
                        "- Linux (Ubuntu/Debian): chạy lệnh sudo apt install build-essential"
                    ),
                    "results": [],
                }
            src = os.path.join(tmpdir, "main.cpp")
            exe = os.path.join(tmpdir, "main.exe" if os.name == "nt" else "main")
            with open(src, "w", encoding="utf-8") as f:
                f.write(code)
            comp = subprocess.run(
                [compiler, "-O2", "-std=c++17", src, "-o", exe],
                capture_output=True, text=True, timeout=12
            )
            if comp.returncode != 0:
                return {"verdict": "CE", "compileError": comp.stderr or comp.stdout, "results": []}
            run_cmd = [exe]
        else:
            return {
                "verdict": "CE",
                "compileError": f"Hệ thống chỉ hỗ trợ chấm ngôn ngữ C (C11) và C++ (C++17), không hỗ trợ: {language}",
                "results": [],
            }

        results = []
        overall_verdict = "AC"
        passed_count = 0

        for idx, tc in enumerate(tests):
            tc_input = tc.get("input", "")
            expected = tc.get("expected", "")
            is_sample = bool(tc.get("isSample", False))
            t0 = time.perf_counter()
            try:
                proc = subprocess.run(
                    run_cmd,
                    input=tc_input,
                    text=True,
                    capture_output=True,
                    timeout=time_limit_sec,
                    cwd=tmpdir,
                )
                elapsed_ms = round((time.perf_counter() - t0) * 1000, 1)
                if proc.returncode != 0:
                    status = "RE"
                    if overall_verdict == "AC":
                        overall_verdict = "RE"
                    results.append({
                        "index": idx + 1,
                        "isSample": is_sample,
                        "status": status,
                        "timeMs": elapsed_ms,
                        "input": tc_input,
                        "expected": expected,
                        "actual": proc.stdout,
                        "error": proc.stderr or f"Exit code {proc.returncode}",
                    })
                else:
                    actual_norm = normalize_output(proc.stdout)
                    expected_norm = normalize_output(expected)
                    if actual_norm == expected_norm:
                        passed_count += 1
                        results.append({
                            "index": idx + 1,
                            "isSample": is_sample,
                            "status": "AC",
                            "timeMs": elapsed_ms,
                            "input": tc_input,
                            "expected": expected,
                            "actual": proc.stdout,
                            "error": "",
                        })
                    else:
                        if overall_verdict == "AC":
                            overall_verdict = "WA"
                        results.append({
                            "index": idx + 1,
                            "isSample": is_sample,
                            "status": "WA",
                            "timeMs": elapsed_ms,
                            "input": tc_input,
                            "expected": expected,
                            "actual": proc.stdout,
                            "error": "",
                        })
            except subprocess.TimeoutExpired:
                elapsed_ms = float(time_limit_ms)
                if overall_verdict == "AC":
                    overall_verdict = "TLE"
                results.append({
                    "index": idx + 1,
                    "isSample": is_sample,
                    "status": "TLE",
                    "timeMs": elapsed_ms,
                    "input": tc_input,
                    "expected": expected,
                    "actual": "",
                    "error": f"Time Limit Exceeded (> {time_limit_ms}ms)",
                })

        return {
            "verdict": overall_verdict,
            "passed": passed_count,
            "total": len(tests),
            "results": results,
        }


class JudgeHandler(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.send_header("Cache-Control", "no-store, must-revalidate")
        super().end_headers()

    def do_OPTIONS(self):
        self.send_response(204)
        self.end_headers()

    def do_GET(self):
        if self.path == "/api/health":
            info = {
                "ok": True,
                "compilers": {
                    "c": bool(shutil.which("gcc") or shutil.which("clang")),
                    "cpp": bool(shutil.which("g++") or shutil.which("clang++")),
                },
            }
            body = json.dumps(info).encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
            return
        super().do_GET()

    def do_POST(self):
        if self.path == "/api/judge":
            length = int(self.headers.get("Content-Length", 0))
            if length <= 0 or length > 512 * 1024:
                self.send_error(400, "Invalid request size")
                return
            raw = self.rfile.read(length)
            try:
                payload = json.loads(raw.decode("utf-8"))
                result = judge_submission(payload)
            except Exception as exc:
                result = {"verdict": "RE", "compileError": str(exc), "results": []}
            body = json.dumps(result, ensure_ascii=False).encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
            return
        self.send_error(404, "Not found")

    def log_message(self, format, *args):
        # Keep console clean
        pass


class ThreadingHTTPServer(socketserver.ThreadingMixIn, http.server.HTTPServer):
    daemon_threads = True
    allow_reuse_address = True


def main():
    parser = argparse.ArgumentParser(description="IT3011 DSA Study Hub Local Judge Server")
    parser.add_argument("--port", type=int, default=8765)
    args = parser.parse_args()
    handler = partial(JudgeHandler, directory=BASE_DIR)
    server = ThreadingHTTPServer(("127.0.0.1", args.port), handler)
    print(f"IT3011 DSA Study Hub server running at http://127.0.0.1:{args.port}")
    print("Press Ctrl+C to stop.")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nServer stopped.")


if __name__ == "__main__":
    main()
