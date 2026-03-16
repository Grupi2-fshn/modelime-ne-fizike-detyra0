import os
import numpy as np
import matplotlib.pyplot as plt

def llogarit_metrikat(t, f):
    """Llogarit derivatin, integralin dhe metrikat e tjera."""
    df = np.gradient(f, t)
    integral = np.cumsum(f) * (t[1] - t[0])
    norm_L2 = np.linalg.norm(f)
    f_max = np.max(f)
    f_min = np.min(f)
    f_mean = np.mean(f)
    return df, integral, norm_L2, f_max, f_min, f_mean

def krijo_grafikun(t, f, save_path):
    """Gjeneron figurën e stilizuar shkencore."""
    plt.rcParams['font.family'] = 'serif'
    fig, ax = plt.subplots(figsize=(10, 6))
    
    ax.plot(t, f, color='darkblue', linewidth=2.5, label=r'$f(t) = \sin(t) + 0.5\cos(3t)$')
    ax.plot(t, f, markevery=50, marker='o', markersize=7, markerfacecolor='orange', 
            markeredgecolor='darkred', linestyle='None', label='Pikat')
    
    ax.set_title("Identiteti Grafik i Grupit", fontsize=16, fontweight='bold')
    ax.set_xlabel("Koha t (s)")
    ax.set_ylabel("Amplituda f(t)")
    ax.grid(True, linestyle='--', alpha=0.7)
    ax.legend()
    
    os.makedirs(os.path.dirname(save_path), exist_ok=True)
    plt.savefig(save_path, dpi=300)
    print(f"\n[SUKSES] Grafiku u ruajt te: {save_path}")

def main():
    t = np.linspace(0, 10, 1000)
    f = np.sin(t) + 0.5 * np.cos(3*t)
    
    df, integral, norm_L2, f_max, f_min, f_mean = llogarit_metrikat(t, f)
    
    print("--- REZULTATET NUMERIKE ---")
    print(f"Norma L2: {norm_L2:.4f}")
    print(f"Maksimumi: {f_max:.4f}")
    print(f"Minimumi: {f_min:.4f}")
    print(f"Mesatarja: {f_mean:.4f}")
    
    krijo_grafikun(t, f, os.path.join("figures", "signature_plot.png"))

if __name__ == "__main__":
    main()