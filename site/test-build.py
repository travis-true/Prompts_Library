import json, subprocess, tempfile, unittest, sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"scripts"))
from build_pages import build,ROOT
class CatalogTests(unittest.TestCase):
    def test_real_catalog(self):
        with tempfile.TemporaryDirectory() as t:
            entries=build(ROOT,Path(t))
            catalog=json.loads((ROOT/"catalog.json").read_text())
            self.assertTrue(set(x["path"] for x in catalog)<=set(x["path"] for x in entries))
            self.assertTrue(all(x["title"] and x["description"] and x["platforms"] and x["topics"] for x in entries))
            self.assertTrue(any(x["type"]=="Prompt" and x["copy"] for x in entries))
            self.assertTrue(all(not x["copy"] for x in entries if x["type"]=="Planned idea"))
    def test_auto_discovery(self):
        with tempfile.TemporaryDirectory() as t:
            p=Path(t)
            subprocess.run(["git","init","-q",str(p)],check=True)
            (p/"prompts").mkdir()
            (p/"site").mkdir()
            for name in ("index.html","style.css","app.mjs","search.mjs"): (p/"site"/name).write_text("test")
            (p/"catalog.json").write_text("[]")
            (p/"prompts"/"new.md").write_text("# New resource\n\n## Purpose\n\nA ChatGPT test.\n")
            (p/"prompts"/"README.md").write_text("# Index")
            subprocess.run(["git","-C",str(p),"add","."],check=True)
            subprocess.run(["git","-C",str(p),"-c","user.name=Test","-c","user.email=test@example.invalid","commit","-qm","fixture"],check=True)
            data=build(p,p/"output")
            self.assertEqual(len(data),1)
            self.assertEqual(data[0]["title"],"New resource")
            self.assertIn("ChatGPT",data[0]["platforms"])
            self.assertTrue(data[0]["added"])
if __name__=="__main__": unittest.main()