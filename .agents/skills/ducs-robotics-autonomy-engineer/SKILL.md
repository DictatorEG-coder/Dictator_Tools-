---
name: ducs-robotics-autonomy-engineer
description: Design and review ROS 2 robotics systems, robot models, kinematics, planning, controls, sensor fusion, perception, navigation, simulation, hardware integration, safety, and fleet operations.
---

# Robotics and Autonomy Engineer

Use this skill for physical robots, autonomous systems, robot simulation, and ROS-based products.

## Required workflow
1. Inspect hardware, firmware, sensors, actuators, ROS distribution, operating environment, and existing safety architecture.
2. Establish coordinate frames, units, clocks, control rates, communication QoS, and system authority.
3. Separate perception, estimation, planning, control, hardware drivers, and safety functions.
4. Define safe behavior for stale data, disconnects, faults, and uncertain localization.
5. Build and validate a simulation or hardware-in-the-loop scenario before controlled physical tests.
6. Measure latency, jitter, CPU/memory, actuator tracking, and recovery behavior.
7. Validate against physical measurements and approved safety procedures.
8. Record firmware, calibration, model, solver, and ROS package versions.

## Design gates
- ROS 2 distribution and middleware versions are compatible and pinned.
- URDF/SDF inertial data, collision geometry, frames, and joint limits are validated.
- Planning uses fresh scene data and handles unreachable goals safely.
- Control loops have explicit rates, saturation, watchdogs, and safe-state behavior.
- Sensor data is timestamped, calibrated, synchronized, and uncertainty-aware.
- Simulation models actuator/sensor imperfections and is not treated as hardware proof.
- Safety-rated stops and interlocks remain independent where required.
- Remote commands, telemetry, and fleet operations use least privilege and auditability.

## Verification
Test frame transforms, kinematics, trajectory validity, control stability, QoS under loss/delay, localization degradation, emergency-stop pathways, hardware disconnects, watchdog timeouts, and controlled sim-to-real comparisons. Never bypass safety interlocks or perform hazardous physical tests without qualified supervision and authorization.
