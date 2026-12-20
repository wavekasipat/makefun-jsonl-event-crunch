#!/usr/bin/env python3
"""NDJSON event rollup, optimized.

Each record is one line with no spaces and exactly the keys "service",
"status", "ms" in one of six orders; the line's opening key selects a
specialized parser. The example's order (service,status,ms) is sliced at
fixed offsets with one index() for the variable-length name; the other
orders locate later keys with index() from the field before. Aggregation
keeps one [count, err, sum, max] list per service in a dict; output is
assembled in bytes, services sorted by code point.
"""
import os

IN = os.environ.get("MAKEFUN_INPUT_DIR") or os.environ.get("IN") or "/input"
OUT = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUT") or "/output"

ERR = 101  # ord('e')


def roll(lines):
    stats = {}
    get = stats.get
    for line in lines:
        if line[1:12] == b'"service":"':  # {"service":"N",...
            k = line.index(b'"', 12)
            name = line[12:k]
            m = line.index(b'"ms":', k)
            if line[k + 2:k + 10] == b'"status"':  # ...,status,"ms":D}
                err = line[k + 12] == ERR
                ms = int(line[m + 5:-1])
            else:  # {"service":"N","ms":D,"status":"ok"}
                i = line.index(b",", m + 5)
                ms = int(line[m + 5:i])
                err = line[-6:-1] == b'"err"'
        elif line[1:6] == b'"ms":':  # {"ms":D,...
            i = line.index(b",", 6)
            ms = int(line[6:i])
            j = line.index(b'"service":"', i)
            if line[i + 1:i + 10] == b'"service"':  # {"ms":D,"service":"N","status":"ok"}
                k = line.index(b'"', j + 11)
                name = line[j + 11:k]
                err = line[k + 12] == ERR
            else:  # {"ms":D,"status":"ok","service":"N"}
                err = line[i + 11] == ERR
                name = line[j + 11:-2]
        else:  # {"status":"ok",...
            err = line[11] == ERR
            i = line.index(b",", 11)  # comma closing the status field
            if line[i + 1:i + 10] == b'"service"':  # {"status":"ok","service":"N","ms":D}
                k = line.index(b'"', i + 12)
                name = line[i + 12:k]
                m = line.index(b'"ms":', k)
                ms = int(line[m + 5:-1])
            else:  # {"status":"ok","ms":D,"service":"N"}
                m = line.index(b'"ms":', i)
                i2 = line.index(b",", m + 5)
                ms = int(line[m + 5:i2])
                j = line.index(b'"service":"', i2)
                name = line[j + 11:-2]
        s = get(name)
        if s is None:
            stats[name] = [1, err, ms, ms]
        else:
            s[0] += 1
            s[1] += err
            s[2] += ms
            if ms > s[3]:
                s[3] = ms
    return stats


def main():
    with open(f"{IN}/{os.listdir(IN)[0]}", "rb") as f:
        data = f.read()
    lines = data.split(b"\n")
    if lines and not lines[-1]:
        lines.pop()
    stats = roll(lines)
    out = b"".join(
        b"%s,%d,%d,%d,%d\n" % (name, s[0], s[1], s[2], s[3])
        for name, s in sorted(stats.items())
    )
    cid = os.listdir(IN)[0]
    cid_out = cid[:-3] if cid.endswith(".in") else cid
    with open(f"{OUT}/{cid_out}.out", "wb") as f:
        f.write(out)


if __name__ == "__main__":
    main()
