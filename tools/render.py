# SPDX-FileCopyrightText: 2026 gaokao-english contributors
# SPDX-License-Identifier: MIT

"""更新公开整卷的阅读页和文本文件，随后执行离线检查。"""
from check import check
from materials import write_materials
from views import ROOT, read, outputs


def write():
    for entry in read(ROOT / "catalog.json"):
        folder = ROOT / entry["path"]
        if not folder.resolve().is_relative_to((ROOT / "papers").resolve()):
            raise ValueError("试卷路径越界")
        meta = read(folder / "paper.json")
        qs = read(folder / "questions.json")
        for name, text in outputs(meta, qs).items():
            dest = folder / name
            if dest.is_symlink():
                raise ValueError(f"不能覆盖符号链接 {name}")
            dest.write_text(text, encoding="utf-8", newline="\n")
    write_materials(ROOT)
    check()


if __name__ == "__main__":
    write()
