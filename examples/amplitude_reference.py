"""Compare two synthetic acquisition scales with the peak-to-peak feature."""
import math


def peak_to_peak(samples):
    if len(samples) < 2:
        raise ValueError("Expected at least two waveform samples.")
    return max(samples) - min(samples)


def normalized_amplitude(output, excitation):
    reference = peak_to_peak(excitation)
    if reference <= 0:
        raise ValueError("A constant excitation has no measurable span.")
    return peak_to_peak(output) / reference


def main():
    waveform = [math.sin(2 * math.pi * index / 100) for index in range(100)]
    output = [0.3 * value + 0.1 for value in waveform]
    reference = [0.5 * value for value in waveform]
    scaled_reference = [100 * value for value in reference]
    first = normalized_amplitude(output, reference)
    second = normalized_amplitude(output, scaled_reference)
    assert math.isclose(first / second, 100.0)
    print(f"synthetic_normalized_amplitudes={first:.6f},{second:.6f}")


if __name__ == "__main__":
    main()

