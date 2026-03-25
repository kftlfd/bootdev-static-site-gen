import os
import sys
from pathlib import Path

from generate import copy_dir, delete_dir, ensure_dir_exists, generate_pages_from_dir


def normpath(*path: str):
    return os.path.normpath(os.path.join(*path))


def get_basepath():
    basepath = sys.argv[1] if len(sys.argv) >= 2 else "/"
    if not basepath or basepath[-1] != "/":
        basepath += "/"
    return basepath


def main():
    root_dir = str(Path(__file__).resolve().parent.parent)
    static_dir = normpath(root_dir, "static")
    public_dir = normpath(root_dir, "public")
    content_dir = normpath(root_dir, "content")
    temolate_path = normpath(root_dir, "template.html")

    basepath = get_basepath()
    print("> basepath:", basepath)

    print("> Cleaninig public dir")
    delete_dir(public_dir)

    ensure_dir_exists(public_dir, static_dir, content_dir)

    print("> Copy static files:")
    copy_dir(static_dir, public_dir)

    print("> Generate content pages:")
    generate_pages_from_dir(content_dir, temolate_path, public_dir, basepath)


if __name__ == "__main__":
    main()
