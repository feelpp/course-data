import gzip
import json
from pathlib import Path

import nbformat

from tools.check_site import (
    validate_jupyter_target,
    validate_search_index,
    validate_worked_example_html,
    validate_worked_example_notebook,
)


def test_search_requires_an_index_and_local_student_pages(tmp_path: Path) -> None:
    index = tmp_path / "pagefind"
    assert validate_search_index(tmp_path)
    index.mkdir()
    manifest = index / "pagefind-entry.json"
    for body in ("<html>Not found</html>", "{}", '{"languages": {}}'):
        manifest.write_text(body, encoding="utf-8")
        assert validate_search_index(tmp_path)

    language = {"hash": "en_test", "wasm": "en", "page_count": 1}
    manifest.write_text(json.dumps({"languages": {"en": language}}))
    for name in (
        "pagefind.js",
        "pagefind-worker.js",
        "pagefind.en_test.pf_meta",
        "wasm.en.pagefind",
        "filter/en_test.pf_filter",
        "index/en_test.pf_index",
    ):
        asset = index / name
        asset.parent.mkdir(exist_ok=True)
        asset.write_bytes(b"test")

    fragment = index / "fragment/en_test.pf_fragment"
    fragment.parent.mkdir()
    course = tmp_path / "course-data"
    course.mkdir()
    (course / "lesson.html").write_text("Trees")
    (course / "lesson-solution.html").write_text("Answers")
    assert validate_search_index(tmp_path)
    fragment.write_bytes(b"invalid")
    assert validate_search_index(tmp_path)

    def check(url: str, content: str = "Decision trees") -> list[str]:
        doc = {"meta": {"title": "Trees"}, "url": url, "content": content}
        fragment.write_bytes(gzip.compress(b"pagefind_dcd" + json.dumps(doc).encode()))
        return validate_search_index(tmp_path)

    assert not check("/course-data/lesson.html")
    assert check("/course-data/lesson.html", content="  ")
    assert check("/course-data/lesson-solution.html")
    assert check("/course-data/lesson%2Dsolution.html#answer")
    assert check("/course-data/course-data/lesson.html")
    assert check("https://example.org/lesson.html")
    assert check("/index.html")
    assert check("/404.html")
    legacy = tmp_path / "search-index.json"
    legacy.write_text("{}")
    assert check("/course-data/lesson.html") == ["Unexpected legacy search index"]
    legacy.unlink()
    duplicate = fragment.with_name("en_duplicate.pf_fragment")
    duplicate.write_bytes(fragment.read_bytes())
    assert any("duplicate" in error for error in validate_search_index(tmp_path))
    duplicate.unlink()
    (course / "lesson.html").rename(course / "index.html")
    assert not check("/course-data/")
    (course / "missing.html").touch()
    assert check("/course-data/")
    (course / "missing.html").unlink()
    (index / "wasm.en.pagefind").unlink()
    assert check("/course-data/")


def test_jupyter_link_accepts_an_existing_local_notebook(tmp_path: Path) -> None:
    page = tmp_path / "course-data" / "foundations" / "lesson.html"
    notebook = tmp_path / "course-data" / "_attachments" / "foundations" / "lesson.ipynb"
    page.parent.mkdir(parents=True)
    notebook.parent.mkdir(parents=True)
    page.write_text("lesson", encoding="utf-8")
    notebook.write_text("{}", encoding="utf-8")

    assert (
        validate_jupyter_target(
            page, "/course-data/_attachments/foundations/lesson.ipynb", tmp_path
        )
        == []
    )


def test_jupyter_link_rejects_unresolved_external_unsafe_and_wrong_targets(tmp_path: Path) -> None:
    page = tmp_path / "course-data" / "lesson.html"
    page.parent.mkdir(parents=True)
    page.write_text("lesson", encoding="utf-8")

    assert validate_jupyter_target(page, "#", tmp_path)
    assert validate_jupyter_target(page, "https://example.org/lesson.ipynb", tmp_path)
    assert validate_jupyter_target(page, "../../outside.ipynb", tmp_path)
    assert validate_jupyter_target(page, "/course-data/_attachments/lesson.txt", tmp_path)
    assert validate_jupyter_target(page, "/course-data/_attachments/missing.ipynb", tmp_path)


def test_worked_example_notebook_requires_ordered_learning_contract() -> None:
    notebook = nbformat.v4.new_notebook(
        cells=[
            nbformat.v4.new_markdown_cell(
                "\n".join(
                    [
                        "## Context",
                        "Importance: Essential (P0)",
                        "## Method",
                        "Importance: Core (P1)",
                        "Mathematical insight — the error scale matters",
                        "## Implementation",
                        "Importance: Essential (P0)",
                        "## Results",
                        "Importance: Essential (P0)",
                        "## Conclusion",
                        "Importance: Essential (P0)",
                    ]
                )
            )
        ]
    )
    assert validate_worked_example_notebook(notebook, "lesson.ipynb") == []

    notebook.cells[0].source = notebook.cells[0].source.replace(
        "## Results\nImportance: Essential (P0)\n", ""
    )
    errors = validate_worked_example_notebook(notebook, "lesson.ipynb")
    assert any("Results heading" in error for error in errors)


def test_worked_example_html_requires_semantic_sections_and_insight() -> None:
    sections = "\n".join(
        (
            f'<div class="sect2 worked-example-{part.lower()}">'
            f'<h3 id="worked-fixture-{part.lower()}">{part}</h3></div>'
        )
        for part in ("Context", "Method", "Implementation", "Results", "Conclusion")
    )
    html = (
        sections
        + "<div>Mathematical insight — a stable theorem</div>"
        + "<strong>Mathematical insight.</strong>"
    )
    assert validate_worked_example_html(html, "lesson.html") == []

    errors = validate_worked_example_html(
        html.replace("worked-example-results", "missing-results"),
        "lesson.html",
    )
    assert any("worked-example-results" in error for error in errors)
