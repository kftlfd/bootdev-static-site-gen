import os
import shutil


def copy_dir(source: str, dist: str):
    if not os.path.exists(source):
        print(f'path "{source}" doesn\'t exist, skipping')
        return

    if os.path.exists(dist):
        shutil.rmtree(dist, ignore_errors=True)
    if not os.path.exists(dist):
        os.mkdir(dist)

    for item in os.listdir(source):
        item_path = os.path.join(source, item)
        dist_path = os.path.join(dist, item)
        if os.path.isfile(item_path):
            print(f"{item_path} -> {dist_path}")
            shutil.copy(item_path, dist_path)
        elif os.path.isdir(item_path):
            copy_dir(item_path, dist_path)


def main():
    src_dir = os.path.abspath(os.path.dirname(__file__))
    static_dir = os.path.normpath(os.path.join(src_dir, "..", "static"))
    public_dir = os.path.normpath(os.path.join(src_dir, "..", "public"))

    print("> Copy static files:")
    copy_dir(static_dir, public_dir)


if __name__ == "__main__":
    main()
