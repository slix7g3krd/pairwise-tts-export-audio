import pytest
import ai.ttsexport as mod

CASES = [
    ("tte_segment_concat", (1,)),
    ("tte_codec_param", (1,)),
    ("tte_temp_cleanup", (1,)),
    ("tte_session_isolate", (1,)),
    ("tte_sample_consistent", (1,)),
    ("tte_file_verify", (1,)),
    ("load_ttsexport", (1,)),
    ("build_ttsexport", (1,)),
    ("render_ttsexport", (1,)),
    ("validate_ttsexport", (1,)),
    ("metrics_ttsexport", (1,)),
    ("audit_ttsexport", (1,)),
    ("fallback_ttsexport", (1,)),
    ("determinism_ttsexport", (1,)),
    ("replay_ttsexport", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None
