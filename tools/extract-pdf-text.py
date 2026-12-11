import hashlib, json, pathlib, shutil, subprocess, sys

pdf = pathlib.Path(sys.argv[1]).resolve()
output = pathlib.Path(sys.argv[2]).resolve()
if pdf == output or output.suffix.lower() != ".txt":
    sys.exit("Specify a separate .txt output path.")
if not shutil.which("osascript"):
    sys.exit("This extractor uses macOS PDFKit via osascript.")
script = '''
ObjC.import("PDFKit");
function run(args) {
    const doc = $.PDFDocument.alloc.initWithURL($.NSURL.fileURLWithPath(args[0]));
    const count = Number(doc.pageCount);
    if (!count) throw Error("No readable PDF pages");
    const pages = [];
    for (let i = 0; i < count; i++)
        pages.push(ObjC.unwrap(doc.pageAtIndex(i).string) || "");
    return JSON.stringify(pages);
}
'''
pages = json.loads(subprocess.check_output(
    ["osascript", "-l", "JavaScript", "-e", script, str(pdf)], text=True, encoding="utf-8"
))
empty = [str(i) for i, page in enumerate(pages, 1) if not page.strip()]
if empty:
    sys.exit("No text layer on page(s) " + ", ".join(empty) +
             "; review and transcribe or OCR before using for comparison.")
clean = ["\n".join(line.rstrip() for line in page.splitlines()).strip("\n") for page in pages]
data = ("\n\n".join(clean) + "\n").encode("utf-8")
output.write_bytes(data)
print(json.dumps({
    "method": "macOS PDFKit text layer",
    "normalization": "UTF-8/LF; strip trailing whitespace; blank line between pages",
    "page_count": len(pages),
    "page_character_counts": [len(page) for page in clean],
    "sha256": hashlib.sha256(data).hexdigest(),
}))
