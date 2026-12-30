from error_detector import detect_error


def test_info_message():
    assert detect_error("INFO Application started") == "INFO"


def test_warning_message():
    assert detect_error("WARNING High memory usage") == "WARNING"


def test_error_message():
    assert detect_error("ERROR Database failed") == "ERROR"


def test_critical_message():
    assert detect_error("CRITICAL Server unavailable") == "CRITICAL"