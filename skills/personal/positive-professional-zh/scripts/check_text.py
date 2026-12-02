#!/usr/bin/env python3
"""Find Chinese wording that merits editorial review; never rewrite automatically."""

from __future__ import annotations

import argparse
import re
import sys
import zipfile
from pathlib import Path
from xml.etree import ElementTree as ET


PATTERNS = {
    "限制性/否定式方案表述": re.compile(
        r"不建议|不应当|不应该|不作为|不预设|不替代|只作为|只针对|仅作为|仅用于|"
        r"不能仅以|不能只看|不是.{0,35}?而是|并非.{0,35}?而是"
    ),
    "重复弱化或讨论式表述": re.compile(
        r"基础不足|能力有限|尚不具备|后续再讨论|进一步商议|进一步讨论|"
        r"可能.{0,12}?(能够|可以|有助于)|大概.{0,12}?(能够|可以)"
    ),
    "需保留的风险边界候选": re.compile(
        r"不得|未经授权|不支持|不能证明|未达到|不承担|不包含|尚无"
    ),
}


def read_paragraphs(path: Path) -> list[tuple[int, str]]:
    suffix = path.suffix.lower()
    if suffix in {".txt", ".md"}:
        return list(enumerate(path.read_text(encoding="utf-8-sig").splitlines(), 1))
    if suffix == ".docx":
        ns = {"w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main"}
        with zipfile.ZipFile(path) as archive:
            xml = archive.read("word/document.xml")
        root = ET.fromstring(xml)
        paragraphs = []
        for index, paragraph in enumerate(root.findall(".//w:p", ns), 1):
            value = "".join(node.text or "" for node in paragraph.findall(".//w:t", ns))
            paragraphs.append((index, value))
        return paragraphs
    raise ValueError("支持的格式：.txt、.md、.docx")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path, help="待审校的 .txt、.md 或 .docx 文件")
    args = parser.parse_args()
    try:
        paragraphs = read_paragraphs(args.file)
    except (OSError, KeyError, ValueError, zipfile.BadZipFile, ET.ParseError) as exc:
        print(f"读取失败：{exc}", file=sys.stderr)
        return 2

    count = 0
    for number, paragraph in paragraphs:
        if not paragraph.strip():
            continue
        for label, pattern in PATTERNS.items():
            matches = list(pattern.finditer(paragraph))
            if matches:
                count += 1
                terms = "、".join(dict.fromkeys(match.group() for match in matches))
                location = "段落" if args.file.suffix.lower() == ".docx" else "行"
                excerpt = paragraph.strip().replace("\t", " ")
                print(f"{location} {number} [{label}] {terms}\n  {excerpt[:180]}")

    print(f"候选项：{count}。逐项判断改写、保留或待确认；本工具不会修改文件。")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
