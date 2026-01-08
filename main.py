import regisztracio
import sorozat
import peldanyositas

regisztracio.bekeres()
szamok=sorozat.sorozat()
nagyobb=sorozat.nagyobb(szamok)
sorozat.konzol_kiir(nagyobb)
sorozat.fajlba_ir(nagyobb)
megrendelok=peldanyositas.beolvasas()
peldanyositas.krumplifej(megrendelok)
peldanyositas.legutolso(megrendelok)