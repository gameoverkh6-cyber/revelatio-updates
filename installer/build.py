"""Create the installer payload from the committed release manifest (Windows CI)."""
from pathlib import Path
import hashlib,json,re,struct,sys

ROOT=Path(__file__).resolve().parent.parent
OUT=ROOT/"installer-output"
APP=OUT/"app"
APP.mkdir(parents=True,exist_ok=True)
release=json.loads((ROOT/"revelatio-release.json").read_text(encoding="utf-8"))
version=release["version"]
assert re.fullmatch(r"[0-9]+\.[0-9]+\.[0-9]+",version)
assert set(release["files"])=={"desktop.py","engine.py","history.py","updater.py"}
for name,entry in release["files"].items():
    data=entry["source"].encode("utf-8")
    assert hashlib.sha256(data).hexdigest()==entry["sha256"],name
    compile(data,name,"exec")
    (APP/name).write_bytes(data)
bootstrap=r'''
from pathlib import Path
import os,runpy,subprocess,sys,traceback

base=Path(__file__).resolve().parent
root=Path(os.environ["LOCALAPPDATA"])/"RevelatioDesktop"
root.mkdir(exist_ok=True)
log=root/"launch.log"
if sys.stdout is None:sys.stdout=open(log,"a",encoding="utf-8")
if sys.stderr is None:sys.stderr=sys.stdout
os.environ["REVELATIO_UPDATE_LAUNCHER"]="1"
BASE_VERSION="__VERSION__"
sys.path.insert(0,str(base))
from updater import load_installed,version_tuple

if len(sys.argv)>1 and sys.argv[1]=="--version-worker":
    path=Path(sys.argv[2])
    sys.path.insert(0,str(path))
    # The base validation module must not shadow an updated updater.
    sys.modules.pop("updater",None)
    sys.argv=[str(path/"desktop.py")]
    runpy.run_path(str(path/"desktop.py"),run_name="__main__")
    sys.exit(0)

if len(sys.argv)>1 and sys.argv[1]=="--self-test":
    os.environ["QT_QPA_PLATFORM"]="offscreen"
    import tempfile
    from PySide6.QtWidgets import QApplication
    from desktop import Window,CSS
    from unittest.mock import patch
    with tempfile.TemporaryDirectory() as tmp,patch("desktop.UpdateService.check"),patch("desktop.AccountWatch.start"),patch("desktop.AccountScan.start"):
        app=QApplication([]);app.setStyle("Fusion");app.setStyleSheet(CSS)
        w=Window(Path(tmp)/"test.db")
        for i in range(w.stack.count()):
            w.navigate(i);app.processEvents()
        w.close()
    print("Embedded runtime and GUI OK",flush=True)
    sys.exit(0)

def launch(path):
    return subprocess.run([sys.executable,str(base/"bootstrap.py"),"--version-worker",str(path)],cwd=str(path)).returncode

pointer=root/"active_version.txt"
version=None
try:
    selected=pointer.read_text(encoding="utf-8").strip()
    if version_tuple(selected)>version_tuple(BASE_VERSION):version=selected
except (OSError,ValueError):pass
if version:
    try:
        code=launch(load_installed(root,version))
        if code==0:sys.exit(0)
        print("Updated version exited:",code,flush=True)
    except Exception:traceback.print_exc()
    try:
        if pointer.read_text(encoding="utf-8").strip()==version:
            os.replace(pointer,root/"failed_version.txt")
    except OSError:pass
sys.exit(launch(base))
'''
(APP/"bootstrap.py").write_text(bootstrap.replace("__VERSION__",version),encoding="utf-8")
(OUT/"version.txt").write_text(version,encoding="utf-8")
# Create the existing geometric Revelatio identity as an ICO without extra dependencies.
size=64
pixels=bytearray()
for y in reversed(range(size)):
    for x in range(size):
        dist=abs(x-31.5)+abs(y-31.5)
        r,g,b=(35,35,59)
        if dist<25:r,g,b=(170,150,247)
        if dist<12:r,g,b=(35,35,59)
        if (x-31.5)**2+(y-31.5)**2<16:r,g,b=(240,233,255)
        pixels.extend((b,g,r,255))
dib=struct.pack("<IIIHHIIIIII",40,size,size*2,1,32,0,len(pixels),0,0,0,0)+pixels+bytes(((size+31)//32)*4*size)
ico=struct.pack("<HHHBBBBHHII",0,1,1,size,size,0,0,1,32,len(dib),22)+dib
(OUT/"revelatio.ico").write_bytes(ico)
print("Prepared release",version)
