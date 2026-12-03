# Simulations

How each attack is reproduced, safely.

## Safety rules I follow

1. Simulations only run inside the `soc-lab` NAT Network, against my own VMs.
2. No real malware. I use built-in OS tools, Atomic Red Team tests, and standard tools like Hydra with tiny wordlists.
3. Every VM has a `clean-baseline` snapshot. I restore it after any test that changes the system.
4. Each simulation file states what was run, from which VM, at what time, and how it was cleaned up. That makes the alert timeline easy to check.

No simulations yet. They start in Phase 2.
