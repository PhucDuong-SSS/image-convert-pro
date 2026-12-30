import unittest,tempfile
from pathlib import Path
from PIL import Image
from image_convert.core import Options,batch
class Tests(unittest.TestCase):
    def test_batch(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d); src=p/'src'; src.mkdir()
            for n in [10,2]: Image.new('RGBA',(100,200),(255,0,0,100)).save(src/f'{n}.png')
            o=Options(width=50,height=50,prefix='anime'); r=batch([src],p/'out',o)
            self.assertFalse(any(x['error'] for x in r)); self.assertTrue(r[0]['source'].endswith('2.png'))
            with Image.open(r[0]['output']) as im: self.assertEqual(im.size,(25,50))
            r2=batch([src],p/'out',o); self.assertNotEqual(r[0]['output'],r2[0]['output'])
    def test_crop(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d); f=p/'a.png'; Image.new('RGB',(100,200)).save(f); r=batch([f],p/'out',Options(format='jpg',width=40,height=40,mode='crop',max_kb=10)); self.assertFalse(r[0]['error']); self.assertLessEqual(r[0]['after'],10240)
if __name__=='__main__': unittest.main()
