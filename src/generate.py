import os
import shutil

from parse_markdown import extract_title, markdown_to_html_node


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


def get_file_content(file_path: str):
    with open(file_path, "r") as f:
        return f.read()


def write_file_content(file_path: str, content: str):
    with open(file_path, "w") as f:
        f.write(content)


def generate_page(
    from_path: str, template_path: str, dest_path: str, basepath: str, verbose=False
):
    if verbose:
        print(
            f"Generating page from {from_path} to {dest_path} using template {template_path}"
        )

    md = get_file_content(from_path)
    templ = get_file_content(template_path)

    html = markdown_to_html_node(md).to_html()
    title = extract_title(md)

    page = templ.replace("{{ Title }}", title)
    page = page.replace("{{ Content }}", html)

    page = page.replace('href="/', f'href="{basepath}')
    page = page.replace('src="/', f'src="{basepath}')

    write_file_content(dest_path, page)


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
