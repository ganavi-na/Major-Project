"""
=============================================================
  ASD Stress Detection - Two-Stage Adaptive Bio-Sensing Demo
  Stage 0: Calibration | Stage 1: Monitoring | Stage 2: ML Alert
=============================================================
"""

import random
import time

# ─────────────────────────────────────────────
#  SIMULATE SENSOR READINGS
# ─────────────────────────────────────────────
def read_hr():
    """Simulate Heart Rate sensor (bpm)"""
    return round(random.uniform(65, 115), 1)

def read_gsr():
    """Simulate GSR sensor (microsiemens)"""
    return round(random.uniform(1.5, 8.5), 2)

# ─────────────────────────────────────────────
#  STAGE 0: PERSONALIZED CALIBRATION
# ─────────────────────────────────────────────
def stage0_calibration(samples=10):
    print("\n" + "="*55)
    print("  STAGE 0: PERSONALIZED CALIBRATION")
    print("="*55)
    print("  Collecting baseline readings... please stay calm.\n")

    hr_readings, gsr_readings = [], []

    for i in range(1, samples + 1):
        hr = read_hr()
        gsr = read_gsr()
        hr_readings.append(hr)
        gsr_readings.append(gsr)
        print(f"  Sample {i:02d} | HR: {hr} bpm | GSR: {gsr} µS")
        time.sleep(0.3)

    hr_mean  = sum(hr_readings)  / len(hr_readings)
    gsr_mean = sum(gsr_readings) / len(gsr_readings)

    # Threshold = mean + 20% buffer
    hr_threshold  = round(hr_mean  * 1.20, 1)
    gsr_threshold = round(gsr_mean * 1.20, 2)

    print(f"\n  ✔ Baseline HR  : {hr_mean:.1f} bpm  → Threshold: {hr_threshold} bpm")
    print(f"  ✔ Baseline GSR : {gsr_mean:.2f} µS   → Threshold: {gsr_threshold} µS")
    print("\n  Calibration complete. Adaptive thresholds saved.")

    return hr_threshold, gsr_threshold

# ─────────────────────────────────────────────
#  STAGE 2: ML CLASSIFIER (SIMULATED)
# ─────────────────────────────────────────────
def stage2_ml_classify(hr, gsr, hr_thresh, gsr_thresh):
    print("\n  ── STAGE 2: ML CLASSIFIER ACTIVATED ──")
    print(f"     Analyzing: HR={hr} bpm, GSR={gsr} µS")
    time.sleep(0.5)

    # Simple weighted rule mimicking ML decision boundary
    hr_excess  = (hr  - hr_thresh)  / hr_thresh
    gsr_excess = (gsr - gsr_thresh) / gsr_thresh
    stress_score = (hr_excess * 0.5) + (gsr_excess * 0.5)

    if stress_score > 0.05:
        print(f"     Stress Score : {stress_score:.3f}  →  ⚠ STRESS CONFIRMED")
        return True
    else:
        print(f"     Stress Score : {stress_score:.3f}  →  ✔ No Stress (False Alarm)")
        return False

# ─────────────────────────────────────────────
#  HAPTIC FEEDBACK + DASHBOARD ALERT
# ─────────────────────────────────────────────
def trigger_haptic_and_alert(hr, gsr):
    print("\n  📳 Haptic Feedback: Vibration triggered on wearable")
    print("  📊 Dashboard Alert: Stress event logged")
    print(f"     → HR: {hr} bpm | GSR: {gsr} µS | Time: {time.strftime('%H:%M:%S')}")
    print("  🔔 Caregiver notified via monitoring dashboard")

# ─────────────────────────────────────────────
#  STAGE 1: CONTINUOUS LOW-POWER MONITORING
# ─────────────────────────────────────────────
def stage1_monitor(hr_threshold, gsr_threshold, cycles=12):
    print("\n" + "="*55)
    print("  STAGE 1: LOW-POWER MONITORING (Real-Time)")
    print("="*55)
    print(f"  HR Threshold : {hr_threshold} bpm")
    print(f"  GSR Threshold: {gsr_threshold} µS\n")

    stress_events = 0

    for cycle in range(1, cycles + 1):
        hr  = read_hr()
        gsr = read_gsr()

        hr_abnormal  = hr  > hr_threshold
        gsr_abnormal = gsr > gsr_threshold

        status = "🟢 NORMAL" if not (hr_abnormal or gsr_abnormal) else "🔴 ABNORMAL"
        print(f"  Cycle {cycle:02d} | HR: {hr:5.1f} bpm | GSR: {gsr:4.2f} µS | {status}")

        if hr_abnormal or gsr_abnormal:
            # Escalate to Stage 2
            stress_confirmed = stage2_ml_classify(hr, gsr, hr_threshold, gsr_threshold)
            if stress_confirmed:
                trigger_haptic_and_alert(hr, gsr)
                stress_events += 1
            print()  # spacing

        time.sleep(0.4)

    print("\n" + "="*55)
    print(f"  SESSION SUMMARY")
    print("="*55)
    print(f"  Total Cycles     : {cycles}")
    print(f"  Stress Events    : {stress_events}")
    print(f"  Normal Cycles    : {cycles - stress_events}")
    print(f"  System Status    : {'⚠ Intervention(s) delivered' if stress_events else '✔ No stress detected'}")
    print("="*55)

# ─────────────────────────────────────────────
#  MAIN
# ─────────────────────────────────────────────
if __name__ == "__main__":
    print("\n╔═══════════════════════════════════════════════════╗")
    print("║  ASD Stress Detection Wearable - System Demo      ║")
    print("║  Two-Stage Adaptive Bio-Sensing Architecture      ║")
    print("╚═══════════════════════════════════════════════════╝")

    # Stage 0: Calibrate user baseline
    hr_thresh, gsr_thresh = stage0_calibration(samples=10)

    time.sleep(0.5)

    # Stage 1 & 2: Monitor and respond
    stage1_monitor(hr_thresh, gsr_thresh, cycles=12)