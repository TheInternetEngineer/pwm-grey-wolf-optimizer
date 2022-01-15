# pwm-grey-wolf-optimizer

Using the Grey Wolf Optimizer, a swarm-intelligence algorithm modeled on wolf pack hunting behavior, to correct PWM output error on an underwater vehicle's motor control.

**Stack:** Python

**Paper:** interim design report, Kocaeli University, 2021/2022

## What this is

A motor's actual yaw angle output doesn't always match the expected value (measured as an error angle). This project uses the Grey Wolf Optimizer to search for a PWM duty cycle adjustment that reduces that error, framed as a minimization problem (`P - E = S`, minimize `S`) and solved by treating the wolves' positions as candidate duty-cycle adjustments. Built on top of, and referencing, prior research at Kocaeli University on object tracking in underwater vehicles.

## Note on this repo

The original project files were lost, this code is recovered by transcribing it directly from the written report, which included the full implementation. It's the actual submitted code, not a rewrite from a description.

## Quickstart

```bash
python gwo.py
```

Runs the optimizer against a Rastrigin benchmark function first (to demonstrate the algorithm converges on a known test function), then runs `pwm_optimize` on an example error/expected-value pair.

## How it works

Wolves are candidate solutions in a search space, each iteration re-ranks the population by fitness, keeps the top three (alpha, beta, gamma), and moves every other wolf toward a position influenced by those three. `pwm_optimize` wraps this general optimizer around the specific PWM problem: given an expected angle and a measured error, it returns a duty cycle adjustment and the resulting left/right motor voltages.

## Result

The optimizer converges correctly on the Rastrigin benchmark function, and produces a duty cycle correction and motor voltage output for example error/expected value pairs, per the report's worked example.

## Limitations

The report is explicit that most of the project's time went into problem framing, not implementation, translating "the motor isn't pointing where it should" into a well-posed optimization problem was the actual hard part. The fitness function used here (Rastrigin) is a generic benchmark, not one derived from the specific motor/PWM system, a stronger version would fit a fitness function to the real system's error characteristics.

## Links

- [Full write-up / case study](#)
