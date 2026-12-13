import sys
import tempfile
import unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'Scripts'))
from validate import validate

class Validation(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory(); self.root=Path(self.tmp.name)
        (self.root/'Intents').mkdir()
    def tearDown(self): self.tmp.cleanup()
    def note(self,name,fields,body=''):
        (self.root/'Intents'/f'{name}.md').write_text('---\n'+fields+'\n---\n'+body,encoding='utf-8')
    def test_valid(self):
        self.note('goal','id: a\ntype: objective\nstage: active\ncompleted: false\ndisposition: normal\nmode: achievement\nrequires: [b]','## Original Intent\n原文')
        self.note('means','id: b\ntype: means\ncompleted: false\ndisposition: normal')
        self.assertEqual(validate(self.root),([],2))
    def test_cycle(self):
        self.note('a','id: a\ntype: means\ncompleted: false\ndisposition: normal\nrequires: [b]')
        self.note('b','id: b\ntype: means\ncompleted: false\ndisposition: normal\nrequires: [a]')
        self.assertTrue(any('cycle' in e for e in validate(self.root)[0]))
    def test_dangling(self):
        self.note('a','id: a\ntype: means\ncompleted: false\ndisposition: normal\nrequires: [missing]')
        self.assertTrue(any('unknown requires' in e for e in validate(self.root)[0]))
    def test_duplicate(self):
        for name in ('a','b'): self.note(name,'id: a\ntype: means\ncompleted: false\ndisposition: normal')
        self.assertTrue(any('duplicate id' in e for e in validate(self.root)[0]))
    def test_invalid(self):
        self.note('a','id: a\ntype: objective\ncompleted: true\ndisposition: obsolete\nmode: wrong\nimportance: true')
        self.assertGreaterEqual(len(validate(self.root)[0]),4)
    def test_duplicate_yaml(self):
        self.note('a','id: a\nid: b\ntype: means\ncompleted: false\ndisposition: normal')
        self.assertTrue(any('duplicate YAML key' in e for e in validate(self.root)[0]))

    def test_non_boolean(self):
        self.note('a','id: a\ntype: means\ncompleted: "false"\ndisposition: normal')
        self.assertTrue(any('boolean' in e for e in validate(self.root)[0]))
    def test_duplicate_completion(self):
        self.note('a','id: a\ntype: means\ncompleted: false\ndisposition: normal')
        (self.root/'Intent Board.md').write_text('- [ ] [[Intents/a]]',encoding='utf-8')
        self.assertTrue(any('must not have a checkbox' in e for e in validate(self.root)[0]))
