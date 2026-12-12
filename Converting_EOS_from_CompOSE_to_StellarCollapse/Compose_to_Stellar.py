import sys
print(sys.version_info.major)
from collections import OrderedDict
import h5py
import numpy as np
import scipy as sp
from ConstantsAndConversions import *

filename = 'eoscompose.h5'
new_file = 'eoscompose_converted_B139.h5'

f = h5py.File(filename, 'r')
n = h5py.File(new_file, 'w')

ye = f['Parameters'].get('yq')     # shape == (71) dtype == f8
rho = f['Parameters'].get('nb')    # shape == (114) dtype == f8
temp = f['Parameters'].get('t')    # shape == (34) dtype == f8

EOS = f['Thermo_qty'].get('thermo')
EOS_index = f['Thermo_qty'].get('index_thermo')     # shape == 24 dtype == i4

yi = f['Composition_pairs'].get('yi')               # shape == (7, 71, 34, 114) dtype == f8 # relative abundance like electron frac for other isotopes
yi_index = f['Composition_pairs'].get('index_yi')   # shape == (7) dtype == i4

micro = f['Micro_qty'].get('micro')                 # shape == (2, 71, 34, 114) dtype == f8
index_micro = f['Micro_qty'].get('index_micro')     # shape == (1) dtype == i4

aav = f['Composition_quadrupels'].get('aav')            # shape == (1, 71, 34, 114) dtype == f8  'Abar'
index_av = f['Composition_quadrupels'].get('index_av')  # shape == (1) dtype == i4
nav = f['Composition_quadrupels'].get('nav')            # shape == (1, 71, 34, 114) dtype == f8
yav = f['Composition_quadrupels'].get('yav')            # shape == (1, 71, 34, 114) dtype == f8
zav = f['Composition_quadrupels'].get('zav')            # shape == (1, 71, 34, 114) dtype == f8

energy_shift_num = 9.24041641437038*10**18

Abar = aav[0]  # shape == (71, 34, 114)
Xa = Abar*0
Xh = Abar*0
Xn = Abar*0
Xp = Abar*0
Zbar = Abar*0
Cs2 = EOS[11]
dedt = Abar*0                   # erg g^-1 K^-1       
dpderho = EOS[10]*(convfmtocm**(-3))*nuetronMassCgs            # fm^-3  convert to  g cm^-3        
dpdrhoe = (EOS[9]*convMeVtoGeV*convGeVtokg*1000)/nuetronMassCgs               # MeV convert to cm^2 s^-2
energy_shift = np.array([energy_shift_num])
entropy = EOS[1]
gamma = EOS[14]
logenergy = np.log10((EOS[6] / clight_cgs**2) + energy_shift_num)  # change units?  E/mc^2 - 1 
                                                 # the log10 of the specific internal energy + the energy shift (to ensure positive energies) in erg/g)
logpress = np.log10(EOS[0] * clight_cgs**2 * convMeVtoGeV * convGeVtog * convfmtocm**-3)    # MeV fm^-3 convert to dyn cm^-2 1MeV = 1.60217733E-6 dyn*cm
logrho = np.log10(rho)         # already in MeV   shape should == (114,)
logtemp = np.log10(temp)       # already in MeV   shape should == (34,)
mu_e = EOS[3]                  # already in MeV
mu_n = EOS[3]*0
mu_p = EOS[3]                  # already in MeV
muhat = EOS[2]                 # already in MeV
munu = EOS[3]*0
pointsrho = np.array([len(logrho)])
pointstemp = np.array([len(logtemp)])
pointsye = np.array([len(ye)])
ye = ye        # shape should == (71,)

Parameters = OrderedDict('Abar': Abar,
              'Xa': Xa,
              'Xh': Xh,
              'Xn': Xn,
              'Xp': Xp,
              'Zbar': Zbar,
              'Cs2': Cs2,
              'dedt': dedt,
              'dpderho': dpderho,
              'dpdrhoe': dpdrhoe,
              'energy_shift': energy_shift,
              'entropy': entropy,
              'gamma': gamma,
              'logenergy': logenergy,
              'logpress': logpress,
              'logrho': logrho,
              'logtemp': logtemp,
              'mu_e': mu_e,
              'mu_n': mu_n,
              'mu_p': mu_p,
              'muhat': muhat,
              'munu': munu, 
              'pointsrho': pointsrho,
              'pointstemp': pointstemp, 
              'pointsye': pointsye, 
              'ye': ye
             )

for i in Parameters:
    n.create_dataset(i, data=Parameters[i])