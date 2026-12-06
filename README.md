# Your Cat's Name and Why It's Called That: One Line

Entry for make.fun competition
`u-jackxyz72-your-cat-s-name-and-why-it-s-called-that-8294ccb0`.

## The entry

> Pickles — on his first night home he knocked a jar of pickles off the
> counter, then sat in the brine like it was his throne.

One line, plain text: the cat's name and the real reason behind it. The
name comes from a single accident on his first night home — a knocked-over
jar, a cat sitting in the brine as if it were his throne. Short, specific,
and it paints this one cat instead of a generic one.

## How it works

`main.py` (pure Python standard library, no dependencies) writes the line
to `/output/entry.txt`. It never deletes or re-permissions the `/output`
directory itself; it only creates the directory if missing and writes the
single output file with mode `0644`.

## Verify

```sh
python3 main.py
cat /output/entry.txt
python3 -c "print(len(open('/output/entry.txt', encoding='utf-8').read().rstrip(chr(10))))"
```

The line is 125 characters (excluding the trailing newline), inside the
gate's 1–280 character range, and byte-identical on every run.
