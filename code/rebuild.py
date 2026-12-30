#!/usr/bin/env python3
"""Extract each TeX archive to a fresh directory and compare the compiled PDF."""
from hashlib import sha256
from pathlib import Path
import os
import re
import shutil
import subprocess
import sys
import tarfile
import tempfile
import zipfile

ROOT = Path(__file__).resolve().parents[1]
TEX = ROOT / "paper/manuscript.tex"
PDF = TEX.with_suffix(".pdf")
STEM = ROOT / "arxiv/frobenius-semigroup-apery-prime-arxiv"
EPOCH = "1798588800"


def compile_archive(exe, suffix):
    archive = Path(str(STEM) + suffix)
    with tempfile.TemporaryDirectory(dir=ROOT) as tmp:
        parent = Path(tmp)
        work = parent / "build"
        work.mkdir()
        if suffix == ".zip":
            with zipfile.ZipFile(archive) as bundle:
                if bundle.namelist() != [TEX.name]:
                    raise ValueError("Unexpected ZIP contents")
                contents = bundle.read(TEX.name)
        else:
            with tarfile.open(archive, "r:gz") as bundle:
                if bundle.getnames() != [TEX.name] or not bundle.getmembers()[0].isfile():
                    raise ValueError("Unexpected tar contents")
                contents = bundle.extractfile(TEX.name).read()
        if contents != TEX.read_bytes():
            raise ValueError("Source mismatch")
        (work / TEX.name).write_bytes(contents)
        config = parent / "fonts.conf"
        config.write_bytes(b'<?xml version="1.0"?>\n<fontconfig></fontconfig>\n')
        env = dict(os.environ, FONTCONFIG_FILE=str(config), SOURCE_DATE_EPOCH=EPOCH)
        result = subprocess.run([str(exe), "--keep-logs", "-Z", "deterministic-mode",
                                 TEX.name], cwd=work, env=env, capture_output=True)
        output = (result.stdout+result.stderr).decode("utf-8", "replace")
        if result.returncode or re.search(r"warning:|error:", output, re.I):
            raise RuntimeError(output)
        log = (work / "manuscript.log").read_text("utf-8")
        if re.search(r"Warning:|Overfull|Underfull|Missing character:|^! |undefined", log, re.M):
            raise ValueError("Inspect the build log for " + archive.name)
        pdf = (work / PDF.name).read_bytes()
        if pdf != PDF.read_bytes():
            raise ValueError("PDF mismatch for " + archive.name)
        print(archive.name, "| clean log | identical PDF |", sha256(pdf).hexdigest())


if __name__ == "__main__":
    command = sys.argv[1] if len(sys.argv) == 2 else "tectonic"
    path = shutil.which(command)
    if not path:
        raise SystemExit("Supply a Tectonic executable path as the only argument.")
    exe = Path(path).resolve()
    print(subprocess.check_output([str(exe), "--version"], text=True).strip(),
          "| SOURCE_DATE_EPOCH=" + EPOCH)
    print("Executable SHA-256", sha256(exe.read_bytes()).hexdigest())
    print("tectonic --keep-logs -Z deterministic-mode manuscript.tex")
    for extension in (".tar.gz", ".zip"):
        compile_archive(exe, extension)
    print("PASS | two separate extractions and deterministic builds")
