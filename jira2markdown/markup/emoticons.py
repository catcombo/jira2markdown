import re

from pyparsing import ParserElement, ParseResults, Regex

from jira2markdown.markup.base import AbstractMarkup


class Emoticon(AbstractMarkup):
    EMOTICONS = {
        ":)": ":slightly_smiling_face:",
        ":(": ":slightly_frowning_face:",
        ":P": ":stuck_out_tongue:",
        ":D": ":smiley:",
        ";)": ":wink:",
        "(y)": ":thumbsup:",
        "(n)": ":thumbsdown:",
        "(on)": ":bulb:",
        "(off)": ":bulb: (off)",
        "(!)": ":warning:",
        "(*)": ":star:",
        "(*r)": ":star: (red)",
        "(*g)": ":star: (green)",
        "(*b)": ":star: (blue)",
        "(*y)": ":star: (yellow)",
        "(/)": ":white_check_mark:",
        "(x)": ":x:",
        "(i)": ":information_source:",
        "(+)": ":heavy_plus_sign:",
        "(-)": ":heavy_minus_sign:",
        "(?)": ":question:",
        "<3": ":heart:",
        "</3": ":broken_heart:",
    }
    PATTERN = "|".join(map(re.escape, EMOTICONS))

    def action(self, tokens: ParseResults) -> str:
        return self.EMOTICONS[tokens[0]]

    @property
    def expr(self) -> ParserElement:
        # Avoid matching part of a word or a numeric bound such as <3.10.
        return Regex(rf"(?<!\S)(?:{self.PATTERN})(?!\w|[.,]\d)").set_parse_action(self.action)
