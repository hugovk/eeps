import datetime as dt

from pep_sphinx_extensions.pep_processor.transforms import pep_footer


def test_get_page_footer_context():
    out = pep_footer.get_page_footer_context("eep-2027")

    assert out["source_link"] == (
        "https://github.com/hugovk/eeps/blob/main/eeps/eep-2027.rst"
    )
    assert out["commit_link"] == (
        "https://github.com/hugovk/eeps/commits/main/eeps/eep-2027.rst"
    )
    # A variable timestamp, don't test the exact value
    assert out["last_modified"]


def test_get_page_footer_context_no_history():
    out = pep_footer.get_page_footer_context("eep-not-found")

    # No git history -> only the static source link
    assert out == {
        "source_link": "https://github.com/hugovk/eeps/blob/main/eeps/eep-not-found.rst",
    }


def test_get_last_modified_timestamps():
    out = pep_footer._get_last_modified_timestamps()

    assert "eep-2027" in out
    # Should be a Unix timestamp and at least this
    assert (
        dt.datetime.fromisoformat(out["eep-2027"]).timestamp() >= 1797379200
    )  # 2026-12-16
