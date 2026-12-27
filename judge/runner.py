"""Runs one solution over a folder of tests, in its own process.

Usage: python3 -I runner.py <solution.py> <entry> <tests_dir> <n> <out_suffix> <mem_mb> [play]

For each test i it loads <tests_dir>/<i>.npz as keyword arguments, calls <entry>(**args),
saves the result to <tests_dir>/<i>.<out_suffix>.npy and reports one JSON line on the
private channel (the original stdout). The solution's own prints are discarded.

With `play`, a test is a number of games against a system that lives in the judge (system.py of the
problem, D-031): <entry>(**args, act=act) is called once per game, `act(x)` sends an action and returns
the system's reply, and the results of all games are saved as one array. The time the system takes is
not the solution's.
"""

import importlib.util
import json
import os
import resource
import sys
import time
import traceback


def main() -> None:
    solution, entry, tests_dir, n, suffix, mem_mb = sys.argv[1:7]
    n, mem_mb = int(n), int(mem_mb)
    play = sys.argv[7:8] == ["play"]

    # Private channel: keep the real stdout, send everything else the solution prints to /dev/null.
    channel = os.fdopen(os.dup(1), "w", buffering=1)
    devnull = os.open(os.devnull, os.O_WRONLY)
    os.dup2(devnull, 1)
    sys.stdout = open(os.devnull, "w")

    # What the system answers comes in on the original stdin, which the solution cannot reach either.
    replies = os.fdopen(os.dup(0), "r") if play else None
    os.dup2(os.open(os.devnull, os.O_RDONLY), 0)
    sys.stdin = open(os.devnull)

    def report(**kw):
        channel.write(json.dumps(kw) + "\n")
        channel.flush()

    waited = 0.0  # in this test, for the system

    def ask(**kw):
        nonlocal waited
        t = time.perf_counter()
        report(**kw)
        line = replies.readline()
        waited += time.perf_counter() - t
        if not line:
            os._exit(1)  # the judge has stopped this run
        return json.loads(line)

    # The memory limit is judged on peak resident memory (reported per test below). The address
    # space cap is only a safety net: virtual size counts reserved-but-unused memory (thread
    # stacks, allocator arenas), so capping it at the limit itself fails innocent solutions.
    if mem_mb > 0:
        try:
            limit = (4 * mem_mb + 1024) * 1024 * 1024
            resource.setrlimit(resource.RLIMIT_AS, (limit, limit))
        except (ValueError, OSError):
            pass

    import numpy as np

    try:
        spec = importlib.util.spec_from_file_location("solution", solution)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        fn = getattr(module, entry)
    except BaseException as e:
        report(test=-1, status="error", detail=_told(e))
        return

    for i in range(n):
        with np.load(os.path.join(tests_dir, f"{i}.npz"), allow_pickle=False) as data:
            args = {k: (v.item() if v.ndim == 0 else v) for k, v in data.items()}
        report(test=i, status="start")
        try:
            waited = 0.0
            t0 = time.perf_counter()
            out = _games(fn, args, i, ask, np) if play else fn(**args)
            elapsed = time.perf_counter() - t0 - waited
        except BaseException as e:
            report(test=i, status="error", detail=_told(e))
            return
        try:
            if out is None:
                raise TypeError("the function returned None: is a `return` missing?")
            arr = np.asarray(out)
            if arr.dtype == object:
                raise TypeError(f"the output is no array of numbers or of text (got {type(out).__name__})")
            np.save(os.path.join(tests_dir, f"{i}.{suffix}.npy"), arr, allow_pickle=False)
        except BaseException as e:
            report(test=i, status="error", detail=_told(e))
            return
        peak_mb = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024  # Linux reports KiB
        report(test=i, status="done", time=elapsed, mem=peak_mb)


def _games(fn, args: dict, test: int, ask, np):
    """Every game of a test, one call of the solution each; what the calls returned, stacked."""
    def plain(x):
        return x.tolist() if isinstance(x, (np.ndarray, np.generic)) else [plain(v) for v in x] if isinstance(x, (list, tuple)) else x

    out, game = [], 0
    while True:
        opened = ask(test=test, status="game", game=game)
        if opened.get("over"):
            return np.asarray(out)

        def act(action=None, _game=game):
            if _game != game:
                raise RuntimeError("this game is over")
            answer = ask(test=test, status="act", action=plain(action))
            if "refused" in answer:
                raise ValueError(answer["refused"])
            reply = answer["reply"]
            return np.asarray(reply) if isinstance(reply, list) else reply

        result = fn(**args, **opened.get("args", {}), act=act)
        if result is None:
            raise TypeError("the function returned None: is a `return` missing?")
        try:
            shape = np.shape(result)
        except ValueError:
            raise TypeError("the function returned a list whose rows have different lengths") from None
        if out and shape != np.shape(out[0]):
            raise TypeError(f"the function returned an array of shape {shape} in game {game + 1}, and of shape {np.shape(out[0])} in game 1")
        ask(test=test, status="ended", result=plain(result))
        out.append(result)
        game += 1


def _told(e: BaseException, lines: int = 12) -> str:
    """The error as Python writes it, without the frames of this file: they are the judge's, not the learner's."""
    t = traceback.TracebackException.from_exception(e)
    seen = t
    while seen:
        seen.stack = traceback.StackSummary.from_list([f for f in seen.stack if f.filename != __file__ and not f.filename.startswith("<frozen")])
        seen = seen.__cause__ or (None if seen.__suppress_context__ else seen.__context__)
    text = "".join(t.format()) if t.stack else "".join(t.format_exception_only())
    return "\n".join(text.strip().splitlines()[-lines:])


if __name__ == "__main__":
    main()
