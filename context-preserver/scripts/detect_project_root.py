#!/usr/bin/env python3
"""Detect project root by looking for common markers."""
import os
import sys

MARKERS = [
    '.git',
    'CLAUDE.md',
    'package.json',
    'Cargo.toml',
    'pyproject.toml',
    'go.mod',
    'pom.xml',
    'build.gradle',
    'CMakeLists.txt',
    '.claude',
]


def find_project_root(start_path=None):
    path = os.path.abspath(start_path or os.getcwd())
    while path != '/':
        for marker in MARKERS:
            if os.path.exists(os.path.join(path, marker)):
                return path
        parent = os.path.dirname(path)
        if parent == path:
            break
        path = parent
    return ''


if __name__ == '__main__':
    print(find_project_root(sys.argv[1] if len(sys.argv) > 1 else None))
