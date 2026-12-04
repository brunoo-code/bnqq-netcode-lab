# BNQQ Netcode Lab

Deterministic Python simulation for studying the parts of a multiplayer game loop that are easy to confuse when diagnosing stutter: server tick rate, client sampling, packet jitter, loss and interpolation delay.

## Run

```powershell
python -m bnqq_netcode --ticks 120 --tick-rate 128 --jitter-ms 2 --loss-percent 0.5
python -m unittest discover -s tests
```

The output is a JSON summary with delivered packets, late snapshots, interpolation delay and the average simulated age of rendered state. It does not connect to a game server or send network traffic.
