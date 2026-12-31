import pytest

from jira2markdown import convert
from jira2markdown.elements import MarkupElements
from jira2markdown.markup.text_effects import Bold


@pytest.mark.parametrize(
    "jira, markdown",
    [
        (":)", ":slightly_smiling_face:"),
        (":(", ":slightly_frowning_face:"),
        (":P", ":stuck_out_tongue:"),
        (":D", ":smiley:"),
        (";)", ":wink:"),
        ("(y)", ":thumbsup:"),
        ("(n)", ":thumbsdown:"),
        ("(on)", ":bulb:"),
        ("(off)", ":bulb: (off)"),
        ("(!)", ":warning:"),
        ("(*)", ":star:"),
        ("(*r)", ":star: (red)"),
        ("(*g)", ":star: (green)"),
        ("(*b)", ":star: (blue)"),
        ("(*y)", ":star: (yellow)"),
        ("(/)", ":white_check_mark:"),
        ("(x)", ":x:"),
        ("(i)", ":information_source:"),
        ("(+)", ":heavy_plus_sign:"),
        ("(-)", ":heavy_minus_sign:"),
        ("(?)", ":question:"),
        ("<3", ":heart:"),
        ("</3", ":broken_heart:"),
    ],
)
def test_emoticons(jira, markdown):
    assert convert(jira) == markdown


def test_in_text():
    assert convert("Ready (y)!\n* Done (/)") == "Ready :thumbsup:!\n- Done :white_check_mark:"


def test_inside_text_effects():
    assert convert("*(*)*") == "**:star:**"
    assert convert("*Great (*)* +Add (+)+ -Remove (-)-") == (
        "**Great :star:** <u>Add :heavy_plus_sign:</u> ~~Remove :heavy_minus_sign:~~"
    )


def test_non_emoticons():
    text = r"f(x) a<3 <3.10 :Python :Data (yes) (x)value \:) https://example.com/(y)"
    assert convert(text) == text


def test_link():
    assert convert("[Yes (y)|https://example.com/(n)]") == "[Yes :thumbsup:](https://example.com/(n))"


def test_custom_elements():
    assert convert("*Option* (x)", elements=MarkupElements([Bold])) == "**Option** (x)"


def test_literal_text():
    assert convert("{{:)}}") == "`:)`"
    assert convert("{noformat}(x){noformat}") == "```\n(x)\n```"
    assert convert("{code:py}(*){code}") == "```py\n(*)\n```"
