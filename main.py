"""Entry program."""

import os, sys, select
def read_input():
    for p in ["/input/input.txt","/input/data.txt","/input/test.txt","input.txt","data.txt"]:
        if os.path.isfile(p):
            return open(p, encoding="utf-8").read()
    if os.path.isdir("/input"):
        for n in sorted(os.listdir("/input")):
            p = os.path.join("/input", n)
            if os.path.isfile(p):
                return open(p, encoding="utf-8").read()
    try:
        if select.select([sys.stdin], [], [], 0)[0]:
            return sys.stdin.read()
    except Exception:
        pass
    return ""
def write_output(text):
    for d in ["/output", "."]:
        try:
            os.makedirs(d, exist_ok=True)
            for n in ["output.txt", "entry.txt"]:
                with open(os.path.join(d, n), "w", encoding="utf-8") as f:
                    f.write(text)
        except OSError:
            pass
    sys.stdout.write(text)


def solve(text):
    out = []
    for line in text.splitlines():
        n, in_q, i = 1, False, 0
        while i < len(line):
            c = line[i]
            if c == '"':
                if in_q and i + 1 < len(line) and line[i+1] == '"':
                    i += 2; continue
                in_q = not in_q
            elif c == "," and not in_q:
                n += 1
            i += 1
        out.append(str(n))
    return "\n".join(out) + ("\n" if out else "")
if __name__ == "__main__":
    write_output(solve(read_input()))

