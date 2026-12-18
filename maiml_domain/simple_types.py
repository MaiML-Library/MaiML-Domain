"""
MaiML Simple Types
Corresponds to: maiml-simpleTypes.xsd
"""

import re

# --- UUID (RFC pattern: v3/v4/v5 only) ---
UUID_PATTERN = re.compile(
    r'^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[3-5][0-9a-fA-F]{3}-[89abAB][0-9a-fA-F]{3}-[0-9a-fA-F]{12}$'
)


# --- NCName (XML 1.0 sec. 2.3 / Namespaces in XML sec. 3) ---
# xs:ID / xs:IDREF derive from xs:NCName. This pattern implements the full
# NameStartChar/NameChar ranges from the XML Name production, including
# the astral-plane range #x10000-#xEFFFF: Python's `str` (and therefore
# `re`) already operates on Unicode code points rather than UTF-16 code
# units, so `\U0001xxxx`-style escapes in a character class match a
# single astral character correctly with no special handling needed.
_NC_NAME_START_CHARS = (
    r"A-Za-z_"
    r"\u00C0-\u00D6\u00D8-\u00F6\u00F8-\u02FF\u0370-\u037D\u037F-\u1FFF"
    r"\u200C-\u200D\u2070-\u218F\u2C00-\u2FEF\u3001-\uD7FF\uF900-\uFDCF\uFDF0-\uFFFD"
    r"\U00010000-\U000EFFFF"
)
_NC_NAME_CHAR_EXTRA = r"0-9\u00B7\u0300-\u036F\u203F-\u2040.\-"
NCNAME_PATTERN = re.compile(
    "^[" + _NC_NAME_START_CHARS + "][" + _NC_NAME_START_CHARS + _NC_NAME_CHAR_EXTRA + "]*$"
)

# --- xs:language (W3C XML Schema builtin type's own pattern facet) ---
# This is the literal facet the XSD spec itself uses to constrain
# xs:language -- syntactic (RFC 3066-shaped tag), not a check against an
# actual language-subtag registry (deliberately out of Domain's scope, see
# README.md's "バリデーションの範囲").
LANGUAGE_TAG_PATTERN = re.compile(r'^[a-zA-Z]{1,8}(-[a-zA-Z0-9]{1,8})*$')

class Uuid(str):
    """UUID string restricted to versions 3, 4, 5 (RFC 4122)."""

    def __new__(cls, value: str) -> "Uuid":
        if not UUID_PATTERN.match(value):
            raise ValueError(
                f"Invalid MaiML UUID: '{value}'. "
                "Must match pattern [0-9a-fA-F]{8}-...-[3-5]xxx-[89abAB]xxx-..."
            )
        return super().__new__(cls, value)

    def __repr__(self) -> str:
        return f"Uuid('{self}')"


class IsoLanguageName(str):
    """ISO language code: 2 or 3 lowercase/uppercase ASCII letters."""

    _PATTERN = re.compile(r'^[a-zA-Z]{2,3}$')

    def __new__(cls, value: str) -> "IsoLanguageName":
        if not cls._PATTERN.match(value):
            raise ValueError(f"Invalid IsoLanguageName: '{value}'")
        return super().__new__(cls, value)


class DecimalFormatString(str):
    """Format string for decimal: '0' or '0.0', '0.00', etc."""

    _PATTERN = re.compile(r'^0(\.0+)?$')

    def __new__(cls, value: str) -> "DecimalFormatString":
        if not cls._PATTERN.match(value):
            raise ValueError(f"Invalid DecimalFormatString: '{value}'")
        return super().__new__(cls, value)


class FloatFormatString(str):
    """Format string for float/double: '0', '0.0', '0.0E0', etc."""

    def __new__(cls, value: str) -> "FloatFormatString":
        if not re.match(r'^0(\.0+)?((E|e)0+)?$', value):
            raise ValueError(f"Invalid FloatFormatString: '{value}'")
        return super().__new__(cls, value)


class IntegerFormatString(str):
    """Format string for integer: must be exactly '0'."""

    def __new__(cls, value: str) -> "IntegerFormatString":
        if value != "0":
            raise ValueError(f"Invalid IntegerFormatString: '{value}' (must be '0')")
        return super().__new__(cls, value)


class DateTimeFormatString(str):
    """
    Format string for dateTime.

    maiml-simpleTypes.xsd's dateTimeFormatStringType pattern is written using
    the literal placeholder notation from the W3C NOTE on date/time formats
    (https://www.w3.org/TR/NOTE-datetime) rather than a real regular
    expression for an actual timestamp: the only valid values are the
    literal string 'YYYY-MM-DDThh:mm:ss', optionally followed by a literal
    '.' plus one or more literal 's' characters (a fractional-second
    placeholder) and/or the literal string 'TZD' (a timezone-designator
    placeholder). Any other value is rejected.
    """

    _PATTERN = re.compile(r'^YYYY-MM-DDThh:mm:ss(\.s+)?(TZD)?$')

    def __new__(cls, value: str) -> "DateTimeFormatString":
        if not cls._PATTERN.match(value):
            raise ValueError(
                f"Invalid DateTimeFormatString: '{value}'. Must be the "
                "literal placeholder pattern 'YYYY-MM-DDThh:mm:ss[.s+][TZD]' "
                "defined by maiml-simpleTypes.xsd "
                "(see https://www.w3.org/TR/NOTE-datetime)."
            )
        return super().__new__(cls, value)


class XsdDateTime:
    """
    xs:dateTime value that Python's datetime cannot represent.

    xs:dateTime (XML Schema 1.0) allows years outside 1..9999 -- negative
    years (``-0001-01-01T00:00:00``) and years with more than four digits
    (``12026-01-01T00:00:00``) -- which ``datetime.datetime`` rejects. Use
    this class for such values; every value datetime CAN represent should
    keep using ``datetime`` (DateTimeType/DateTimeListType/
    ContentDateTimeListType accept both).

    The value is held as its validated lexical form (``lexical``) plus the
    parsed components. Equality compares the lexical form. ``to_datetime()``
    converts to ``datetime`` when the year is 1..9999, otherwise raises
    ValueError.
    """

    # XML Schema 1.0 xs:dateTime lexical space (year 0000 is not allowed).
    _PATTERN = re.compile(
        r"^(?P<year>-?(?:[1-9][0-9]{3,}|0[0-9]{3}))-(?P<month>[0-9]{2})-(?P<day>[0-9]{2})"
        r"T(?P<hour>[0-9]{2}):(?P<minute>[0-9]{2}):(?P<second>[0-9]{2})(?P<fraction>\.[0-9]+)?"
        r"(?P<tz>Z|[+-][0-9]{2}:[0-9]{2})?$"
    )
    __slots__ = ("lexical", "year", "month", "day", "hour", "minute", "second", "fraction", "tz")

    def __init__(self, lexical: str):
        m = self._PATTERN.match(lexical or "")
        if not m or int(m.group("year")) == 0:
            raise ValueError(f"Invalid xs:dateTime lexical form: {lexical!r}")
        g = m.groupdict()
        month, day = int(g["month"]), int(g["day"])
        hour, minute, second = int(g["hour"]), int(g["minute"]), int(g["second"])
        if not 1 <= month <= 12 or not 1 <= day <= 31:
            raise ValueError(f"Invalid xs:dateTime month/day: {lexical!r}")
        if hour == 24:
            if minute or second or (g["fraction"] and int(g["fraction"][1:])):
                raise ValueError(f"Invalid xs:dateTime: 24:00:00 only: {lexical!r}")
        elif hour > 23 or minute > 59 or second > 59:
            raise ValueError(f"Invalid xs:dateTime time of day: {lexical!r}")
        for name, value in (("lexical", lexical), ("year", int(g["year"])), ("month", month),
                            ("day", day), ("hour", hour), ("minute", minute), ("second", second),
                            ("fraction", g["fraction"] or ""), ("tz", g["tz"])):
            object.__setattr__(self, name, value)

    def __setattr__(self, name, value):
        raise AttributeError("XsdDateTime is immutable")

    def __eq__(self, other):
        return isinstance(other, XsdDateTime) and other.lexical == self.lexical

    def __hash__(self):
        return hash(("XsdDateTime", self.lexical))

    def __str__(self):
        return self.lexical

    def __repr__(self):
        return f"XsdDateTime({self.lexical!r})"

    def __deepcopy__(self, memo):
        return self

    def __copy__(self):
        return self

    def to_datetime(self):
        """Convert to datetime.datetime (year 1..9999 only)."""
        from datetime import datetime, timedelta, timezone

        if not 1 <= self.year <= 9999:
            raise ValueError(f"Python datetime cannot represent year {self.year}: {self.lexical!r}")
        tzinfo = None
        if self.tz == "Z":
            tzinfo = timezone.utc
        elif self.tz:
            sign = -1 if self.tz[0] == "-" else 1
            tzinfo = timezone(sign * timedelta(hours=int(self.tz[1:3]), minutes=int(self.tz[4:6])))
        micro = int((self.fraction[1:] + "000000")[:6]) if self.fraction else 0
        hour, extra = (0, timedelta(days=1)) if self.hour == 24 else (self.hour, timedelta(0))
        return datetime(self.year, self.month, self.day, hour, self.minute, self.second,
                        micro, tzinfo=tzinfo) + extra


__all__ = [
    "Uuid", "IsoLanguageName", "DecimalFormatString",
    "FloatFormatString", "IntegerFormatString", "DateTimeFormatString",
    "XsdDateTime", "NCNAME_PATTERN", "LANGUAGE_TAG_PATTERN",
]
