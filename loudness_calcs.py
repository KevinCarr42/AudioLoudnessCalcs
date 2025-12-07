import numpy as np
import pyloudnorm as pyln
import scipy.signal as sps
import soundfile as sf

WIDTH = 60
LABEL_WIDTH = 28
VALUE_WIDTH = WIDTH - LABEL_WIDTH


def true_peak_oversampled(audio_data, factor=4):
    oversampled = sps.resample_poly(audio_data, factor, 1)
    peak = np.max(np.abs(oversampled))
    peak_db = 20 * np.log10(peak)
    return peak, peak_db


def line(label, value, unit=""):
    value_block = f"{value:0.1f} {unit}".rstrip()
    return f"{label:<{LABEL_WIDTH}}{value_block:>{VALUE_WIDTH}}"


def print_report(filename, integrated_lufs, true_peak_db, true_peak_db_oversampled, target_lufs=None):
    border = "─" * WIDTH
    print("\n\n" + border)
    title = f" Loudness Report for: {filename} "
    print(title.center(WIDTH))
    print(border)

    print(line("True Peak:", true_peak_db, "dBFS"))
    print(line("True Peak (oversampled):", true_peak_db_oversampled, "dBTP"))
    print(line("Integrated LUFS:", integrated_lufs, "LUFS"))

    if target_lufs is not None:
        print(line("Target LUFS:", target_lufs, "LUFS"))
        diff = target_lufs - integrated_lufs
        direction = "INCREASE" if diff > 0 else "DECREASE"
        print(line(f"{direction} Volume by:", abs(diff), "dB"))

    print(border)


def calc_loudness(filepath, target_lufs=None):
    audio_data, sample_rate = sf.read(filepath)
    meter = pyln.Meter(sample_rate)

    integrated_lufs = meter.integrated_loudness(audio_data)
    _, true_peak_db = true_peak_oversampled(audio_data, 1)
    _, true_peak_db_oversampled = true_peak_oversampled(audio_data, 4)

    print_report(
        filename=filepath.split("\\")[-1],
        integrated_lufs=integrated_lufs,
        true_peak_db=true_peak_db,
        true_peak_db_oversampled=true_peak_db_oversampled,
        target_lufs=target_lufs
    )


if __name__ == '__main__':
    target_lufs = -10
    file = r"music_song.wav"
    calc_loudness(file, target_lufs)
