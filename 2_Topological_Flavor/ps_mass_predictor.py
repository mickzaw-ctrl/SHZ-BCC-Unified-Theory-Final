import numpy as np
import matplotlib.pyplot as plt

M_BCC = 5e15 
V_ub_bare = 0.00329
V_ub_pdg = 0.00369
V_ub_sm_rge = 0.00647 

required_shift = 0.00278 

y_couplings = np.linspace(0.1, 1.5, 200)
M_scalar_predicted = M_BCC / np.exp(required_shift * (16 * np.pi**2) / (y_couplings**2))

plt.figure(figsize=(10, 6))
plt.plot(y_couplings, M_scalar_predicted, 'b-', lw=3, label=r'Wymagana Masa Skalara $\Delta_R$')
plt.fill_between(y_couplings, 0, 1000, color='gray', alpha=0.3, label='Wykluczone przez LHC (< 1 TeV)')

idx_o1 = np.argmin(np.abs(y_couplings - 1.0))
mass_o1 = M_scalar_predicted[idx_o1]
plt.plot(1.0, mass_o1, 'r*', markersize=15, label=f'Predykcja dla $y=1$ ($M_{{\Delta}} \\approx {mass_o1/1e12:.1f} \\times 10^{{12}}$ GeV)')

plt.yscale('log')
plt.xlim(0.1, 1.5)
plt.ylim(1e2, 1e16)
plt.title('Odwrócone RGE: Topologia Zmusza Naturę do Nowej Cząstki', fontsize=14)
plt.xlabel('Siła sprzężenia ciężkiego skalara ($y_{\Delta}$)', fontsize=12)
plt.ylabel('Przewidywana Masa Skalara $M_{\Delta}$ [GeV]', fontsize=12)
plt.grid(True, linestyle=':', alpha=0.7)
plt.legend(fontsize=11)
plt.tight_layout()
plt.savefig('/home/user/pati_salam_mass_prediction.png', dpi=300)
print("Wygenerowano wykres predykcji masy.")
