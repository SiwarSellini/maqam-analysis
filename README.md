# Maqam Analysis
*Detecting the microtones of Arabic music — the notes that live between the piano keys.*

## The Problem: When Arabic Music Meets Western Tools
## The Problem: When Arabic Music Meets Western Tools

While Western music relies on only 12 notes per octave — the semitones we find on the piano — Arabic music digs deeper to explore further intervals. It divides those semitones to reveal its defining feature: quarter tones. Western tools, trained to work on a 12-semitone grid, ignore the Arabic scale and round these quarter tones to the nearest semitone, treating them as wrong notes.

Having studied this music for years, watching its most delicate notes vanish so easily when exposed to Western software frustrated me deeply — and that is why I decided to build this project.

## 🎵 How it works

1. **Audio Loading:** Load the recording of a *taqsim* in *maqam Rast*.
2. **Visual Inspection:** Generate and display both the waveform and spectrogram to ensure melodic clarity and signal quality.
3. **Pitch Extraction:** Extract note-by-note fundamental frequencies ($f_0$) using the `pYIN` algorithm.
4. **Cent Conversion:** Convert extracted frequencies to cents (where $1\text{ semitone} = 100\text{ cents}$), making microtonal quarter-tones visible at $\approx 50\text{ cents}$.
5. **Tonal Profile Histogram:** Construct a pitch distribution histogram to reveal the *maqam* signature—displaying its scale degrees as distinct peaks, with microtonal intervals landing between standard Western pitch classes.

## 📊 Results

![Maqam Rast Pitch Signature](Empreinte_Rast.png)
*Figure 1: Pitch distribution histogram of the Rast taqsim, displaying clear peaks whose positions reveal the maqam's microtonal structure.*

The pitch distribution analysis reveals the structural footprint of **Maqam Rast**:

* **Microtonal Peaks:** Several peaks fall *between* the 100-cent marks of the Western tempered grid — offset by roughly a quarter tone (~50 cents) from the nearest tempered note. These capture the neutral degrees characteristic of Rast, such as the *sikah*, which do not exist on a piano.
* **Tonal Hierarchy:** The highest peaks correspond to the most prominent, stable notes (the tonic and pivot degrees) of the *taqsim*, showing how the performer anchors and navigates the *maqam* scale.

## ⚠️ Limitations & Future Work

This first version reveals *that* microtonal degrees are present, but it does not yet identify *which* degree each peak represents. Because the reference pitch (C4) is arbitrary and not aligned with the tonic of the piece, the peaks are measured relative to a fixed note rather than to the maqam's own foundation. The tool can therefore show that a peak falls between two Western semitones — a quarter tone — without yet naming it (e.g. confirming it as the *sikah*).

**Next steps:**
* **Anchor the reference on the tonic:** automatically detect the most prominent peak (the tonic) and measure all degrees relative to it, so the scale can be read directly in the language of the maqam.
* **Automatic maqam classification:** use the pitch histogram as a feature to train a model that recognizes the maqam from a recording.
* **Extend to other traditions:** apply the same analysis to Tunisian *malouf* and other modal repertoires.