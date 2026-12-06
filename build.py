import os, subprocess, sys

ONEFILE = True
NAME = "auto-login"

env = os.environ.copy()
env["PLAYWRIGHT_BROWSERS_PATH"] = "0"

def run(*cmd):
    print(">", " ".join(cmd))
    subprocess.run(cmd, check=True, env=env)

py = sys.executable
run(py, "-m", "pip", "install", "--upgrade",
    "pyinstaller", "playwright", "pyotp", "cryptography")
run(py, "-m", "playwright", "install", "chromium")

run(py, "-m", "PyInstaller", "main.py",
    "--name", NAME,
    "--icon", "icon.ico",
    "--onefile" if ONEFILE else "--onedir",
    "--clean", "--noconfirm",
    "--collect-all", "playwright",
    "--hidden-import", "pyotp",
    "--hidden-import", "cryptography.hazmat.primitives.kdf.scrypt")

print("\ndone.\nfile location: dist/" + (NAME + ".exe" if ONEFILE else NAME + "/"))