// Las órdenes se consumen una sola vez. Se mantiene la dirección tomada al pulsar.
function jump(run) {
    if (run.dash && run.ground < 0 && run.grace <= 0 && run.motion.charged) {
        run.motion.requested = true;
    } else run.buffer = run.rules.buffer;
}

export function accept(run, input) {
    if (run.route.trap) return;
    const { dash, player, motion } = run;
    if (input.dash && dash) {
        dash.request(input.aim?.x ?? input.dx ?? 0, input.aim?.y ?? input.dy ?? 0, player.facing);
    }
    if (input.jump) {
        if (dash?.active || (input.dash && dash?.ready)) run.jumpAfterDash = run.rules.skillBuffer;
        else jump(run);
    }
    if (input.skill) {
        motion.requested = true;
        motion.direction = Math.sign(input.skillDirection || input.dx || player.facing);
    }
}

export function stepSize(run, seconds) {
    const { dash, motion } = run;
    if (run.route.trap) return Math.min(seconds, 1 / 120, run.route.trap);
    dash?.launch(run);
    if (run.jumpAfterDash && !dash.active) {
        jump(run);
        run.jumpAfterDash = 0;
    }
    const dt = Math.min(seconds, 1 / 120, dash?.active || Infinity, dash?.cooldown || Infinity,
        motion.active || Infinity, motion.cooldown || Infinity, run.route.slow || Infinity);
    run.jumpAfterDash = Math.max(0, run.jumpAfterDash - dt);
    return dt;
}

export function clearOrders(run) {
    if (!run) return;
    run.preview = null;
    if (run.dash) run.dash.pending = 0;
    if (!run.motion) return;
    run.buffer = run.jumpAfterDash = run.motion.pending = 0;
    run.motion.requested = false;
}
