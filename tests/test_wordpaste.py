import pytest
import web.wordpaste as mod

CASES = [
    ("wpc_style_whitelist", (1,)),
    ("wpc_numbering_continue", (1,)),
    ("wpc_table_convert", (1,)),
    ("wpc_image_reupload", (1,)),
    ("wpc_single_undo", (1,)),
    ("wpc_clipboard_type", (1,)),
    ("load_wordpaste", (1,)),
    ("build_wordpaste", (1,)),
    ("render_wordpaste", (1,)),
    ("validate_wordpaste", (1,)),
    ("metrics_wordpaste", (1,)),
    ("audit_wordpaste", (1,)),
    ("fallback_wordpaste", (1,)),
    ("determinism_wordpaste", (1,)),
    ("replay_wordpaste", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None
