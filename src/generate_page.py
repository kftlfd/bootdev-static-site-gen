from parse_markdown import extract_title, markdown_to_html_node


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
