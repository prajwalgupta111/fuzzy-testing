from hypothesis import given, strategies as st
from updated_processor import sanitize_string, parse_int_list, reverse_words

from hypothesis import given, strategies as st
from updated_processor import sanitize_string, parse_int_list, reverse_words

# Test 1: sanitize_string should not crash
@given(st.text() | st.none())
def test_sanitize_string_no_crash(s):
    try:
        sanitize_string(s)
    except Exception as e:
        assert False, f"sanitize_string crashed with: {e}"

# Test 2: parse_int_list should not crash
@given(st.text() | st.none())
def test_parse_int_list_no_crash(s):
    try:
        parse_int_list(s)
    except Exception as e:
        assert False, f"parse_int_list crashed with: {e}"

# Test 3: reverse_words should not crash
@given(st.text() | st.none())
def test_reverse_words_no_crash(s):
    try:
        reverse_words(s)
    except Exception as e:
        assert False, f"reverse_words crashed with: {e}"