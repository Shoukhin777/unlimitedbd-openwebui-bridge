# Created and owned by Shoukhin.
import unittest,json,copy,tempfile
from pathlib import Path
from unittest.mock import patch,MagicMock
from core import run
E=json.loads(Path(__file__).with_name("example.json").read_text())
class Tests(unittest.TestCase):
    def test_request(self):
        self.assertFalse(run(E)["stream"])
    def test_role(self):
        self.assertEqual(run(E)["messages"][0]["role"],"user")
    def test_limit(self):
        self.assertRaises(ValueError,run,dict(E,max_tokens=2000))
    def test_response(self):
        from core import normalize;self.assertEqual(normalize({"choices":[{"message":{"content":"demo"}}]})["text"],"demo")
    def test_tool_denial(self):
        from core import normalize;self.assertRaises(ValueError,normalize,{"choices":[{"message":{"content":"x","tool_calls":[{}]}}]})
    def test_live_mock(self):
        from core import live
        with patch.dict("os.environ",{"OPENWEBUI_ACCESS_TOKEN":"synthetic"}),patch("core.request",return_value={"choices":[{"message":{"content":"sample"}}]}) as q:self.assertEqual(live(E,"https://example.test")["text"],"sample");self.assertEqual(q.call_args.args[1],"/api/chat/completions")
