import os
import shutil
import sys

from generate_page import generate_page


def delete_dir(path: str):
    if os.path.exists(path):
        print(f"Deleting dir: {path}")
        shutil.rmtree(path, ignore_errors=True)


def ensure_dir_exists(*path: str, verbose=False):
    for p in path:
        if not os.path.exists(p):
            os.mkdir(p)
            if verbose:
                print(f"Created dir: {p}")


def copy_dir(source: str, dest: str):
    ensure_dir_exists(dest)

    for item in os.listdir(source):
        item_path = os.path.join(source, item)
        dest_path = os.path.join(dest, item)
        if os.path.isfile(item_path):
            print(f"{item_path} -> {dest_path}")
            shutil.copy(item_path, dest_path)
        elif os.path.isdir(item_path):
            copy_dir(item_path, dest_path)


def generate_pages_from_dir(
    content_path: str, template_path: str, dest_path, basepath: str
):
    ensure_dir_exists(dest_path)

    for item in os.listdir(content_path):
        item_path = os.path.join(content_path, item)
        if os.path.isdir(item_path):
            generate_pages_from_dir(
                os.path.join(content_path, item),
                template_path,
                os.path.join(dest_path, item),
                basepath,
            )
        else:
            item_dest = os.path.join(dest_path, item.replace(".md", ".html"))
            print(f"{item_path} -> {item_dest}")
            generate_page(item_path, template_path, item_dest, basepath)


def normpath(*path: str):
    return os.path.normpath(os.path.join(*path))


def main():
    src_dir = os.path.abspath(os.path.dirname(__file__))
    root_dir = os.path.normpath(os.path.join(src_dir, ".."))
    static_dir = normpath(root_dir, "static")
    public_dir = normpath(root_dir, "public")
    content_dir = normpath(root_dir, "content")
    temolate_path = normpath(root_dir, "template.html")

    basepath = sys.argv[1] if len(sys.argv) >= 2 else "/"
    if not basepath or basepath[-1] != "/":
        basepath += "/"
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
