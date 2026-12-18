"""XsdDateTime：Python の datetime で表せない xs:dateTime（年が 1〜9999 の範囲外）。"""
import copy
from datetime import datetime, timedelta, timezone

import pytest

import maiml_domain as m


@pytest.mark.parametrize("lexical, year", [
    ("-0001-01-01T00:00:00", -1),
    ("12026-01-01T00:00:00Z", 12026),
    ("0001-01-01T00:00:00", 1),
    ("-12345-06-30T23:59:59.123+09:00", -12345),
])
def test_valid_lexical_forms(lexical, year):
    v = m.XsdDateTime(lexical)
    assert v.lexical == lexical and str(v) == lexical and v.year == year


@pytest.mark.parametrize("lexical", [
    "0000-01-01T00:00:00",          # XML Schema 1.0 は 0000 年を許さない
    "2026-13-01T00:00:00", "2026-12-32T00:00:00", "2026-12-18T24:00:01",
    "2026-12-18T25:00:00", "2026-12-18", "abc", "",
])
def test_invalid_lexical_forms(lexical):
    with pytest.raises(ValueError):
        m.XsdDateTime(lexical)


def test_immutable_equal_and_hashable():
    a, b = m.XsdDateTime("-0001-01-01T00:00:00"), m.XsdDateTime("-0001-01-01T00:00:00")
    assert a == b and hash(a) == hash(b) and copy.deepcopy(a) == a
    with pytest.raises(AttributeError):
        a.year = 1


def test_to_datetime():
    assert m.XsdDateTime("2026-12-18T24:00:00Z").to_datetime() == \
        datetime(2026, 12, 19, tzinfo=timezone.utc)
    assert m.XsdDateTime("2026-12-18T08:00:00.5-05:30").to_datetime() == \
        datetime(2026, 12, 18, 8, 0, 0, 500000, tzinfo=timezone(-timedelta(hours=5, minutes=30)))
    with pytest.raises(ValueError):
        m.XsdDateTime("12026-01-01T00:00:00").to_datetime()


@pytest.mark.parametrize("cls, kw", [
    (m.DateTimeType, "value"), (m.DateTimeListType, "values"), (m.ContentDateTimeListType, "values"),
])
def test_datetime_containers_accept_both(cls, kw):
    out_of_range = m.XsdDateTime("-0001-01-01T00:00:00")
    normal = datetime(2026, 12, 18)
    if kw == "value":
        assert cls(key="ex:a", value=out_of_range).value is out_of_range
        assert cls(key="ex:a", value=normal).value is normal
    else:
        assert cls(key="ex:a", values=[normal, out_of_range]).values == [normal, out_of_range]
    with pytest.raises(TypeError):
        cls(key="ex:a", **{kw: "2026-12-18T00:00:00" if kw == "value" else ["2026-12-18T00:00:00"]})
