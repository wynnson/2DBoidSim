# 2D Boid Simulation

<div align="center">
<img width="720" alt="Boids simulation" src="https://github.com/user-attachments/assets/52458f3f-239e-4974-9f3b-3391f961f5cc" />
</div>

## Description

A simple 2D flocking simulation built with Pygame using the classic **Boids algorithm**.

Each boid makes decisions using only nearby neighbors and three local steering behaviors:

- **Alignment**: steer toward the average heading of nearby boids
- **Cohesion**: steer toward the local center of the flock
- **Separation**: steer away from nearby boids to avoid crowding

Modifications can be made in `config.py` to change behavior.

## Controls

```bash
Left Click - spawn a boid
```

## Requirements

#### Venv:
Python virtual environment is recommended.

```bash
python -m venv .venv
source .venv/bin/activate
```

#### Install:
```bash 
pip install -r requirements.txt
```

## Run
Inside your venv,
```bash 
python3 -m src.main 
```
