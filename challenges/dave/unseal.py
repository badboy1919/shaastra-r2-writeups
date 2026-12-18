import sys
sys.path.insert(0, r"C:\Users\AAYUSH~1\AppData\Local\Temp\lucky\osint\genesis")
from genesis.vault import unseal
blob="sealed:1997082902140000d2a6c0de008849eae297b2ef60329a83ba6c300ea10642924b01e9c36f2d7d0376257c897b13a44d203382ae2da68c471d65bdee1e"
for k in ["29081997","29081997 ","19970829","08291997","290897"]:
    try:
        print(repr(k), "->", unseal(blob,k))
    except Exception as e:
        print(repr(k), "FAIL", e)
