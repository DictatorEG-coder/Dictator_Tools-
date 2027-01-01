# Robotics, Autonomy, and Control Systems

Treat a robot as a cyber-physical system with strict timing, coordinate-frame, safety, and hardware constraints. Separate planning from control, estimation from perception, and simulation assumptions from real hardware behavior. Start with actual actuators, sensors, environment, ROS distribution, and safety envelope.

## /ros2-system-architecture
Design ROS 2 nodes, components, lifecycle, topics, services, actions, QoS, executors, composition, namespaces, and launch structure. Define message ownership, discovery, timing, restart behavior, and diagnostics. Pin a supported ROS distribution and compatible middleware; do not mix ROS 1 or end-of-life Gazebo Classic examples into a modern stack.

## /robot-description-urdf-sdf
Model links, joints, inertial properties, collision/visual geometry, transmissions, sensors, frames, and naming in URDF/Xacro or SDF. Validate mass/inertia plausibility, joint limits, frame conventions, and simulator conversion. Keep visual meshes separate from collision approximations and record mesh scale/units.

## /robot-kinematics-dynamics
Specify forward/inverse kinematics, Jacobians, singularities, workspace, joint limits, dynamics, friction, payload, and actuator constraints. Define tolerances, solution selection, and unreachable-target behavior. Validate against known poses and independent reference calculations.

## /robot-motion-planning
Design collision-aware planning with configuration spaces, state validity, sampling/optimization methods, constraints, trajectory smoothing, time parameterization, and replanning. Define planning-scene freshness, dynamic obstacle handling, cancellation, and safe fallback. Test narrow passages, singularities, and unreachable goals.

## /robot-control-systems
Select PID, cascaded, feedforward, model predictive, impedance, force, or torque control based on plant dynamics and hardware. Define sampling rates, latency, saturation, anti-windup, filtering, stability margins, watchdogs, and safe-state transitions. Validate in simulation and on controlled hardware under approved procedures.

## /robot-sensor-fusion
Design timestamped sensor pipelines, calibration, coordinate transforms, synchronization, filtering, state estimation, and uncertainty propagation. Define frame trees, clock drift, stale-data handling, outlier rejection, and covariance semantics. Test dropped messages, delayed measurements, sensor disagreement, and motion distortion.

## /robot-perception-pipeline
Architect camera, depth, lidar, radar, IMU, and tactile processing with calibration, preprocessing, detection, segmentation, tracking, and confidence. Define latency budgets, data association, occlusion behavior, model provenance, and degraded modes. Keep perception confidence separate from safety authorization.

## /autonomous-navigation
Build mapping, localization, global/local planning, costmaps, obstacle avoidance, recovery behaviors, and behavior orchestration. Specify map frames, localization quality gates, dynamic obstacles, unknown-space policy, and route completion semantics. Test localization loss, blocked routes, sensor degradation, and multi-floor transitions.

## /robot-simulation-and-sim-to-real
Choose Gazebo, Webots, MuJoCo, or another simulator based on ROS integration, contact dynamics, sensors, rendering, and training throughput. Model actuator delay, sensor noise, friction, backlash, calibration error, and domain randomization. Validate policies against hardware logs and controlled experiments; simulation success is not real-world proof.

## /robot-hardware-integration
Define driver lifecycle, device discovery, firmware compatibility, bus protocols, calibration, watchdogs, fault reporting, and resource ownership. Handle partial startup, disconnects, reconnects, stale commands, and firmware mismatch. Keep hardware-specific code behind stable interfaces and test with hardware-in-the-loop where possible.

## /robot-safety-engineering
Perform hazard analysis for motion, power, payload, workspace, human proximity, and communication loss. Define independent safety-rated systems where required, protective stops, speed/force limits, interlocks, emergency-stop behavior, and restart authorization. Software commands or AI perception must not replace certified safety hardware or qualified risk assessment.

## /robot-fleet-and-telemetry
Design robot identity, mission dispatch, state reporting, maps, reservations, charging, software rollout, fleet health, and remote diagnostics. Define offline behavior, command expiry, idempotency, access control, audit history, bandwidth limits, and staged updates. Avoid unrestricted remote control or exposure of sensitive camera streams.

Deliver a robot system diagram, frame tree, interface/QoS matrix, control and safety envelope, simulation plan, hardware validation matrix, and failure-recovery specification.
