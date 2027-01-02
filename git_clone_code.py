import shutil
import os
import subprocess

path="code"
if os.path.isdir(path):
    shutil.rmtree(path)

subprocess.run(["git","clone","https://github.com/violin788788/code"])