import librosa
import librosa.display
import matplotlib.pyplot as plt
import numpy as np

(y,sr)= librosa.load("Rast.wav", offset=50, duration=30)
duree= len(y)/sr
duree_m=duree//60
duree_s=duree%60
print("Fichier chargé avec succès !")
print(f"Durée de l'audio: {duree_m:.0f}min{duree_s:.0f}s.")


plt.figure(figsize=(10,4))
librosa.display.waveshow(y,sr=sr)
plt.savefig("onde_rast.png", dpi=300)
print("✅ L'image 'onde_rast.png' a été sauvegardée dans ton dossier Projet MAQAM !")

D= librosa.stft(y)
amplitude= np.abs(D)
S_db = librosa.amplitude_to_db(amplitude, ref=np.max)

librosa.display.specshow(S_db, sr=sr, x_axis='time', y_axis='log')
plt.colorbar(format='%+2.0f dB')
plt.title("Spectrogramme du Maqam Rast")
plt.savefig("spectrogramme_rast.png")
plt.show()

(f0, voiced_flag,voiced_prob)= librosa.pyin(y,sr=sr,fmin=180,fmax=700)
times=librosa.times_like(f0,sr=sr)
plt.figure(figsize=(10,4))
plt.plot(times,f0)

plt.xlabel("Temps(s)")
plt.ylabel("Fréquence (HZ)")
plt.title("Extraction de la fréquence fondamentale — Maqam Rast (extrait 0:50–1:20)")
plt.savefig("frequence_rast.png", dpi=150)
plt.show()
f_ref=librosa.note_to_hz('C4')
f0_cents=1200*np.log2(f0/f_ref)
plt.figure(figsize=(14, 6))
plt.plot(times, f0_cents, color='blue', linewidth=1)

for c in range(-1200, 1300, 100):
    plt.axhline(y=c, color='gray', linewidth=0.5, linestyle='--')
plt.title("Hauteur en cents — Maqam Rast")
plt.xlabel("Temps (s)")
plt.ylabel("Hauteur (cents)")
plt.savefig("cents_rast.png", dpi=150)
plt.show()

cents_propres = f0_cents[~np.isnan(f0_cents)]
cents_octave = cents_propres % 1200
plt.figure(figsize=(12, 6))
plt.hist(cents_octave, bins=50, color="pink")
plt.title("Empreinte Digitale du Rast")
plt.xlabel("Hauteur (cents)")
plt.ylabel("Nombre d'occurrences")
plt.xticks(range(0, 1250, 50), rotation=45)          
plt.grid(axis='x', linestyle='--', linewidth=0.5)
plt.savefig("Empreinte_Rast.png")
plt.show()
print("✅ Analyse terminée — 5 images générées")