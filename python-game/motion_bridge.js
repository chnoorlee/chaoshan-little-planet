// These functions belong to the supplied Three.js build. Keep vector and
// quaternion operations on the very same objects as the renderer.
const motionGeometry = {
    tangent: VS,
    transport: HS,
    turn: WS,
    orientation: GS,
    hypot: Math.hypot,
    exp: Math.exp,
    animate(player, dt, airborne, verticalSpeed) {
        player.character.update({
            elapsed: player.elapsed, dt, moving: player.moving, airborne,
            verticalSpeed, ...player.presentation
        });
    }
};
