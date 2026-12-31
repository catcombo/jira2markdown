from jira2markdown.parser import convert


class TestMailTo:
    def test_basic_conversion(self):
        assert convert("[mailto:box@example.com]") == "<box@example.com>"

    def test_alias(self):
        assert convert("[box@example.com|mailto:box@example.com]") == "<box@example.com>"
        assert convert("[Some text|mailto:home_box@domain-name.com]") == "[Some text](mailto:home_box@domain-name.com)"


class TestLink:
    def test_basic_conversion(self):
        assert convert("[http://example.com]") == "<http://example.com>"
        assert convert("[ftp://example.com]") == "<ftp://example.com>"
        assert convert("[WWW.EXAMPLE.COM]") == "<https://WWW.EXAMPLE.COM>"

    def test_alias(self):
        assert convert("[Example text|http://example.com]") == "[Example text](http://example.com)"

    def test_text(self):
        assert convert("[Text in square brackets]") == "[Text in square brackets]"
        assert convert("[Some text|]") == r"[Some text\|]"
        assert convert("[Some text|More text]") == r"[Some text\|More text]"


class TestAttachment:
    def test_basic_conversion(self):
        assert convert("[^attachment.ext]") == "[attachment.ext](attachment.ext)"

    def test_filename_with_spaces(self):
        assert convert("[^report draft.pdf]") == "[report draft.pdf](report%20draft.pdf)"

    def test_filename_with_literal_percent(self):
        assert convert("[^report%20draft.pdf]") == "[report%20draft.pdf](report%2520draft.pdf)"

    def test_filename_with_parentheses_and_hash(self):
        assert convert("[^report (v2)#.pdf]") == "[report (v2)#.pdf](report%20%28v2%29%23.pdf)"


class TestMention:
    USERNAMES = {
        "100:internal-id": "elliot",
    }

    def test_basic_conversion(self):
        assert convert("[~100:internal-id]") == "@100:internal-id"
        assert convert("[~100:internal-id]", self.USERNAMES) == "@elliot"

    def test_prefix(self):
        assert convert("[~accountId:100:internal-id]") == "@100:internal-id"
        assert convert("[~accountid:100:internal-id]", self.USERNAMES) == "@elliot"

    def test_alias(self):
        assert convert("[Firstname Lastname|~accountid:100:internal-id]") == "@100:internal-id"
        assert convert("[Firstname Lastname|~accountid:100:internal-id]", self.USERNAMES) == "@elliot"

    def test_spacing(self):
        assert convert("text[~userA]") == "text @userA"
        assert convert("[~userA]text") == "@userA text"
        assert convert("[~userA][~userB]") == "@userA @userB"
        assert convert("[~userA] [~userB]") == "@userA @userB"
        assert convert("[~userA]\t[~userB]") == "@userA\t@userB"
        assert convert("[~userA]\n[~userB]") == "@userA\n@userB"

    def test_punctuation(self):
        assert convert("[~userA].") == "@userA."
        assert convert("[~userA]:") == "@userA:"
        assert convert("[~userA]?") == "@userA?"


class TestUrl:
    def test_bare_url_is_unchanged(self):
        assert convert("See http://example.com/-path- now") == "See http://example.com/-path- now"
