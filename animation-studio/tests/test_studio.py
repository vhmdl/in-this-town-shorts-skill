"""Run python -m unittest discover -s tests -v (no credits, no Blender needed)."""
import sys,json,tempfile,shutil,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"scripts"))
import studio
class PlanTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory();self.root=Path(self.temp.name)/"project";studio.init(self.root)
    def tearDown(self):self.temp.cleanup()
    def mutate(self,name,fn):
        p=self.root/name;d=json.loads(p.read_text());fn(d);p.write_text(json.dumps(d))
    def test_valid(self):
        p,s=studio.validate(self.root);self.assertEqual(p["fps"],30);self.assertEqual(len(s),3)
    def test_duplicate_shot(self):
        self.mutate("shots.json",lambda x:x["shots"][1].update(id=x["shots"][0]["id"]))
        with self.assertRaises(ValueError):studio.validate(self.root)
    def test_invalid_gaze(self):
        self.mutate("shots.json",lambda x:x["shots"][0]["actors"][0]["beats"][0].update(gaze=[2,0]))
        with self.assertRaises(ValueError):studio.validate(self.root)
    def test_unaligned_audio(self):
        (self.root/"voice.wav").write_bytes(b"fake")
        self.mutate("project.json",lambda x:x.update(audio={"file":"voice.wav","timing_source":"estimated","words":[]}))
        with self.assertRaises(ValueError):studio.validate(self.root)
    def test_path_escape(self):
        with self.assertRaises(ValueError):studio.bounded(self.root,"../outside")
if __name__=="__main__":unittest.main()
