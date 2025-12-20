# Loudness Calculator

A simple audio mastering tool that analyzes audio files to determine how much limiting is needed to reach target loudness levels.

## Output

The tool generates a loudness report showing:
- **True Peak** - Maximum peak level in the audio
- **Integrated LUFS** - Perceived loudness measurement
- **Target LUFS** - Desired loudness level (optional)
- **Volume Adjustment** - How much gain needed to reach target (optional)

### Example Reports

with target of -10 LUFS:
```
────────────────────────────────────────────────────────────
            Loudness Report for: music_song.wav
────────────────────────────────────────────────────────────
True Peak:                                         -7.7 dBFS
True Peak (oversampled):                           -7.5 dBTP
Integrated LUFS:                                  -22.9 LUFS
Target LUFS:                                      -10.0 LUFS
INCREASE Volume by:                                  12.9 dB
────────────────────────────────────────────────────────────
```

without target LUFS:
```
────────────────────────────────────────────────────────────
            Loudness Report for: music_song.wav             
────────────────────────────────────────────────────────────
True Peak:                                         -7.7 dBFS
True Peak (oversampled):                           -7.5 dBTP
Integrated LUFS:                                  -22.9 LUFS
────────────────────────────────────────────────────────────
```
