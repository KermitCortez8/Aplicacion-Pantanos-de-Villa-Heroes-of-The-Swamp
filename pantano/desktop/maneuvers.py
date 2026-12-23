"""Órdenes pendientes y límites exactos entre movimiento normal y habilidad."""

from math import inf


def accept(run, dx, dy):
    if run.route.trap:
        clear_orders(run)
        return
    if run.dash and run.dash.requested:
        run.dash.request(dx, dy, run.facing_left)
    if run.motion.requested and not run.motion.direction:
        run.motion.direction = dx or (-1 if run.facing_left else 1)


def step_size(run, seconds):
    dash, motion = run.dash, run.motion
    if run.route.trap:
        return min(seconds, 1 / 120, run.route.trap)
    if dash:
        dash.launch(run)
        if run.jump_after_dash and not dash.active:
            run.jump()
            run.jump_after_dash = 0
    dt = min(seconds, 1 / 120, (dash and dash.active) or inf, (dash and dash.cooldown) or inf,
             motion.active or inf, motion.cooldown or inf, run.route.slow or inf)
    run.jump_after_dash = max(0, run.jump_after_dash - dt)
    return dt


def clear_orders(run):
    run.buffer = run.jump_after_dash = run.motion.pending = 0
    run.motion.requested = False
    run.motion.direction = 0
    if run.dash:
        run.dash.pending = 0
        run.dash.aim = None
        run.dash.requested = False
