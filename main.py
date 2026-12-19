import os
import shutil

os.makedirs('/output', exist_ok=True)
shutil.copy('entry.jpg', '/output/entry.png')
