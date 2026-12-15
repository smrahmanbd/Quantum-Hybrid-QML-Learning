"""Your turn: budget your own hybrid QML study (module 3.8).
Fill in my_plan() with the design you would actually propose, then run this file."""


def my_plan():
    # TODO (you): choose these for a study you care about, e.g. EV-charging demand classification or a traffic forecaster.
    # Think about the trade-off: more parameters and shots give a better model and cleaner gradients,
    # but machine time grows with (2 * params + 1) * batch * iters * shots.
    return dict(params=20, batch=20, iters=100, shots=1000, ms_per_shot=1.0, optimiser="parameter-shift")  # or "spsa"


def machine_hours(p):
    circuits_per_step = 2 if p["optimiser"] == "spsa" else 2 * p["params"] + 1
    total_shots = circuits_per_step * p["batch"] * p["iters"] * p["shots"]
    return total_shots, total_shots * p["ms_per_shot"] / 3.6e6


if __name__ == "__main__":
    plan = my_plan(); shots, hours = machine_hours(plan)
    print(plan); print(f"total shots {shots:.2e}, machine time {hours:.1f} hours")
    print("Fits in a day." if hours <= 24 else "Too long for one day: reduce parameters, shots or iterations, or try SPSA.")
