
# Parametric Rocket Simulator

## What to Run
Run Restructured_final_cp.py to use the completed program.

## Attribution
Original project created by lolpopdei-skunkworks.

You are welcome to study, modify, extend and build upon this software.

Redistributions must retain the original copyright notice and MIT License terms. Please credit the original project when publishing derivative works.





    ## Project Description: ##

ROCKET SIMULATOR & PARAMETRIC GEOMETRY PROJECT
==================================================

Project Type: Educational Physics, Geometry and Computational Modelling
Development Period: September - December 2026
Completion Date: December 30, 2026
Final Version: 1.0
Project Status: COMPLETED AND ARCHIVED

PROJECT OVERVIEW
----------------

An educational Python project exploring numerical motion simulation, parametric geometry, component-based mass calculations, surface-area mathematics and theoretical aerospace concepts.

Originally developed as a basic one-dimensional motion simulator, the project expanded into a broader computational modelling program over approximately three months.

The project combines mathematics, physics, geometry, numerical methods and Python programming.

REPOSITORY STRUCTURE
--------------------

- missile_original.py
  Original one-dimensional vertical motion simulator.

- missile_real_time_variant.py
  Real-time variant of the original motion simulator.

- Parametric_rocket_v1.py
  Earlier parametric geometry and mass-property implementation.

- Restructured.py
  Restructured version of the parametric program.

- Restructured_final_cp.py
  Later integrated implementation containing centre-of-pressure calculations.

- math tester.py
  Mathematical testing and experimentation.

- Integral testing.py
  Integral testing and numerical calculation experiments.

- rocket_simulator_development_log.txt
  Chronological record of the project's development and milestones.

IMPLEMENTED FEATURES
--------------------

MOTION SIMULATION

- One-dimensional vertical motion simulation.
- Numerical integration.
- Fixed time-step calculations.
- Real-time simulation timing.
- Launch-angle geometry.
- Trigonometric calculations.

PARAMETRIC GEOMETRY

Six nose profiles:

- Conical.
- Hemispherical.
- Long elliptical.
- Parabolic.
- Tangent ogive.
- Haack series (C = 0).

Six fin configurations:

- Rectangular.
- Swept.
- Tapered swept.
- Delta.
- Clipped delta.
- Trapezoidal.

PHYSICAL AND GEOMETRIC CALCULATIONS

- Component dimensions and positions.
- Component mass calculations.
- Mass moments.
- Combined centre-of-mass calculations.
- Theoretical centre-of-pressure calculations.
- Static-margin estimation.
- Exposed cylindrical surface area.
- Nose-profile surface area.
- Exposed fin surface area.
- Total surface-area calculations.
- Overall geometric dimensions.

NUMERICAL METHODS
-----------------

The project uses Python mathematical functions and SciPy numerical integration.

The quad() integration function is used for selected geometric calculations, including the Haack C = 0 nose profile.

COORDINATE CONVENTION AND UNITS
-------------------------------

The parametric geometry program uses a bottom-up axial coordinate convention.

- The base represents the zero-metre reference position.
- Component positions increase towards the nose tip.
- SI units are used, including metres, kilograms and square metres.

Surface-area calculations account for exposed surfaces and aim to exclude covered mating faces between connected components.

SETUP AND USAGE
---------------

Requires Python 3 and SciPy for the numerical integration functionality.

Install SciPy using:

pip install scipy

The original motion simulation scripts can be run using:

python missile_original.py

python missile_real_time_variant.py

The parametric program can be run using the appropriate integrated Python script.

The later integrated implementation is Restructured_final_cp.py.

DEVELOPMENT DOCUMENTATION
-------------------------

The full development history is documented in:

rocket_simulator_development_log.txt

This document records the progression from the original motion simulation through the development of parametric geometry, mass calculations, surface-area methods and theoretical stability calculations.

PROJECT LIMITATIONS
-------------------

This project is an educational computational model.

Its theoretical aerodynamic and stability calculations are not a validated real-world flight assessment.

The program is intended for mathematical investigation, software development and educational exploration.

FINAL PROJECT STATUS
--------------------

The project was completed and archived on December 30, 2026, as Version 1.0.

Further subjects, including more advanced motion modelling, aerodynamic theory and dynamic stability, remain possible areas of future academic study.

They are not unfinished requirements of the archived version.

The overall objective was to develop a deeper understanding of mathematics, physics and computational modelling through independent programming, experimentation and mathematical investigation.

That objective has been achieved through the completion of Version 1.0.

==================================================
PROJECT STATUS: COMPLETED AND ARCHIVED
==================================================i
