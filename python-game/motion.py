"""Character controller adapted from the supplied Chaoshan Little Planet build.

World positions are relative to the planet's centre. The upward direction
changes with every step. Three.js owns the vectors and collision mesh, while
Python advances the player, tests the terrain and chooses the animation state.
"""

from math import ceil, isfinite

STEP = 1 / 60  # 一次物理计算推进 1/60 秒，画面可以按不同帧率刷新。
SKIN = 0.0003
MIN_GROUND_DOT = 0.7  # 地面法线和头顶方向越接近，点积越接近 1。陡墙不能当路走。
GRACE_TIME = 0.075  # 物理层预留了 75 毫秒的起跳宽限期，当前玩法没有开放跳跃。
PROBE_LIFT = 0.025
SNAP_DISTANCE = 0.05

# 比如还剩半步的时间，返回 0.5，画面就取前后两个位置的中点。
def interpolation(body):
    return min(1, body.accumulator / STEP)


def _resolve(body):
    return body.collision.resolve(
        body.position, body.up, body.height, body.radius, body.velocity
    )

# 把检测起点往头顶方向抬高一点，再往脚下找地面。
def _probe(body, lift, distance):
    origin = body.position.clone().addScaledVector(body.up, lift)
    return body.collision.supportAt(origin, body.up, distance)


def find_support(body, initial):
    lift = body.radius if initial else PROBE_LIFT
    hit = _probe(body, lift, max(8, body.height * 4))
    body.support = hit
    if body.grounded:
        body.jumpHeight = 0
    elif hit:
        body.jumpHeight = max(0, hit.distance - lift - SKIN)
    # 脚下有地面还不够。坡度要缓、角色没有明显上升、脚也要足够贴近地面。
    if (hit and hit.normal.dot(body.up) > MIN_GROUND_DOT
            and body.velocity.dot(body.up) <= 0.02
            and hit.distance - lift < (0.03 if initial else 0.004)):
        body.grounded = True
        body.groundNormal.copy(hit.normal)
        body.jumpHeight = 0


def reset_body(body, position):
    body.position.copy(position)
    body.up.copy(position).normalize()
    body.velocity.setScalar(0)
    body.accumulator = 0
    body.jumpPending = False
    body.jumpHeight = 0
    body.traveled = 0
    normal = _resolve(body)
    body.grounded = bool(normal)
    if normal:
        body.groundNormal.copy(normal)
    find_support(body, True)
    body.coyote = GRACE_TIME if body.grounded else 0
    body.previousPosition.copy(body.position)

# 下小台阶时让双脚贴住地面，正在向上跳时直接退出。
def stick_to_ground(body):
    """Snap down small drops while walking. Leave an upward jump alone."""
    if body.velocity.dot(body.up) > 0.5:
        return
    hit = _probe(body, PROBE_LIFT, PROBE_LIFT + SNAP_DISTANCE)
    if not hit:
        return
    alignment = hit.normal.dot(body.up)
    if alignment <= MIN_GROUND_DOT:
        return
    gap = hit.distance - PROBE_LIFT - body.radius * (1 - alignment) / alignment
    if gap > SNAP_DISTANCE:
        return
    if gap > 0:
        body.position.addScaledVector(body.up, -gap)
        _resolve(body)
    fall = body.velocity.dot(body.up)
    if fall < 0:
        body.velocity.addScaledVector(body.up, -fall)
    body.grounded = True
    body.groundNormal.copy(hit.normal)
    body.jumpHeight = 0

# 在前方由近到远试三个落脚点。找到矮台阶就调整传入的方向，并返回 True。
def auto_step(body, direction):
    """Probe three distances ahead to find low steps the player can climb."""
    for i in range(1, 4):
        origin = body.position.clone()
        origin.addScaledVector(direction, i / 3 * body.radius * 2)
        origin.addScaledVector(body.up, body.radius * 2)
        hit = body.collision.supportAt(origin, body.up, body.radius * 4)
        if not hit or hit.normal.dot(body.up) <= MIN_GROUND_DOT:
            continue
        rise = hit.point.clone().sub(body.position).dot(body.up)
        if body.radius * 0.1 < rise < body.radius * 1.5:
            direction.copy(hit.point).addScaledVector(body.up, rise * 0.5)
            direction.sub(body.position).normalize()
            return True
    return False


def tick(body, amount, sprint, geo):
    """Advance by exactly one 60 Hz physics tick on the spherical world."""
    position, velocity, up = body.position, body.velocity, body.up
    start, old_up = position.clone(), up.clone()
    was_grounded = body.grounded
    up.copy(position).normalize()  # 球心指向脚下的方向，就是这里的“上”。

    # 在球面上走几步，“上”就变了。先分出竖直速度，把行走方向转到新的地面上，再合起来。
    vertical = velocity.dot(old_up)
    speed = velocity.clone().addScaledVector(old_up, -vertical).length()
    if speed > 1e-9:
        velocity.copy(geo.transport(velocity, old_up, up)).multiplyScalar(speed)
    else:
        velocity.setScalar(0)
    velocity.addScaledVector(up, vertical)
    # coyote 记录起跳宽限期还剩几秒。跳过一次就清零，防止在空中再跳。
    body.coyote = GRACE_TIME if body.grounded else max(0, body.coyote - STEP)
    if body.jumpPending:
        if body.coyote > 0:
            velocity.addScaledVector(up, 6.3 - velocity.dot(up))
            body.grounded = False
            body.coyote = 0
        body.jumpPending = False

    amount = max(0, min(1, amount))
    stepping = False
    if amount > 0:
        direction = geo.tangent(up, body.direction)
        if body.grounded:
            stepping = auto_step(body, direction)
        scale = 2.2 if sprint else 1.12
        velocity.addScaledVector(direction, 12.6 * STEP * amount * scale)
    if not body.grounded:
        velocity.addScaledVector(up, -24.7212 * STEP)
    velocity.multiplyScalar(0.92 if amount > 0 or not body.grounded else 0.65)
    velocity.clampLength(0, body.radius * 0.9 * 3 / STEP)

    # 跑得越快，一步可能跨得越远。把它拆成小段，逐段检查碰撞，减少穿墙。
    parts = max(3, ceil(velocity.length() * STEP / (body.radius * 0.35)))
    body.grounded = stepping
    for _ in range(parts):
        up.copy(position).normalize()
        position.addScaledVector(velocity, STEP / parts)
        normal = _resolve(body)
        if normal:
            body.grounded = True
            body.groundNormal.copy(normal)

    up.copy(position).normalize()
    find_support(body, False)
    if was_grounded and not body.grounded:
        stick_to_ground(body)
    delta = position.clone().sub(start)
    delta.addScaledVector(old_up, -delta.dot(old_up))  # 扣掉上下位移，原地跳不算走路。
    body.traveled += delta.length()

# 把每帧经过的时间攒起来。比如从零开始攒了 1/30 秒，就连续调用两次 tick。
def advance(body, elapsed, direction, amount, sprint, jump, geo):
    """Accumulate frame time so the controls behave the same at different FPS."""
    body.traveled = 0
    body.jumpPending = body.jumpPending or jump  # 本帧不够走一步，就先记住这次按键。
    body.accumulator += min(0.25, max(0, elapsed))
    initial_up = body.up.clone()
    while body.accumulator + 1e-12 >= STEP:
        body.accumulator = max(0, body.accumulator - STEP)
        body.previousPosition.copy(body.position)
        body.direction.copy(geo.transport(direction, initial_up, body.up))
        tick(body, amount, sprint, geo)

# 物理位置决定碰撞。显示位置在前后两次计算的结果之间插值，让画面更平滑。
def sync(player, geo):
    """Interpolate the displayed pose between successive physics steps."""
    body = player.physics
    player.position.copy(body.position)
    player.normal.copy(body.up)
    player.grounded = body.grounded
    player.jumpHeight = body.jumpHeight
    player.renderPosition.lerpVectors(
        body.previousPosition, player.position, interpolation(body)
    )
    player.renderNormal.copy(player.renderPosition).normalize()
    player.renderForward.copy(
        geo.transport(player.forward, player.normal, player.renderNormal)
    )
    group = player.group
    group.position.copy(player.renderPosition)
    group.quaternion.copy(geo.orientation(player.renderNormal, player.renderForward))
    group.up.copy(player.renderNormal)

# 新开局按地形高度放置角色，读档时用保存的位置和朝向。
def reset_player(player, point, heading, geo):
    """Spawn at the surface or restore a recorded position and heading."""
    if heading is None:
        player.normal.copy(point).normalize()
        player.forward.copy(geo.tangent(player.normal))
        radius = player.world.sampleRadius(player.normal)
        if not (radius and isfinite(radius) and radius > 0):
            radius = player.world.radius
        reset_body(player.physics, player.normal.clone().multiplyScalar(radius + PROBE_LIFT))
    else:
        reset_body(player.physics, point)
        player.normal.copy(point).normalize()
        player.forward.copy(geo.tangent(player.normal, heading))
    player.movementDirection.copy(player.forward)
    player.jumpWasDown = False
    player.speed = 0
    player.moving = 0
    sync(player, geo)

# 从这里开始读。move 读按键，advance 决定调用几次 tick，sync 把结果写到模型上。
def move(player, elapsed, keys, camera_forward, geo):
    """Read input in camera space, simulate the player and animate the rig."""
    dt = min(0.25, max(0, elapsed))
    if not dt:
        return
    player.elapsed += dt
    amount = min(1, geo.hypot(keys.x, keys.y))  # 限制输入强度，防止同时按 W 和 D 跑得更快。
    direction, normal = player.movementDirection, player.normal
    if amount > 0.01:
        forward = geo.tangent(normal, camera_forward or player.forward)  # 把视线投到脚下的平面上。
        right = forward.clone().crossVectors(forward, normal).normalize()
        direction.copy(forward).multiplyScalar(keys.y)  # W、S 控制前后。
        direction.addScaledVector(right, keys.x).normalize()  # 加上 A、D，再把方向向量长度调到 1。
        amount *= min(1, max(0, player.movementLimiter(direction)))
    # 物理层保留了起跳判断。当前游戏传入的 jump 始终为 False，空格用来喊人。
    old_normal = normal.clone()
    body = player.physics
    advance(body, dt, direction, amount, keys.sprint,
            keys.jump and not player.jumpWasDown, geo)
    player.jumpWasDown = keys.jump
    normal.copy(body.up)
    player.forward.copy(geo.transport(player.forward, old_normal, normal))
    direction.copy(geo.transport(direction, old_normal, normal))
    height_speed = body.velocity.dot(normal)
    player.speed = body.velocity.clone().addScaledVector(normal, -height_speed).length()
    player.moving = min(2.3, player.speed / 2.4)
    if amount > 0.01 and player.speed > 0.001:
        turn = 1 - geo.exp(-dt * 15)
        player.forward.copy(geo.turn(player.forward, direction, normal, turn))
    sync(player, geo)  # 直接更新 player 对象，调用方无需接收新的坐标。
    player.ungrounded = 0 if player.grounded else player.ungrounded + dt
    airborne = not player.grounded and (
        height_speed > 1 or player.ungrounded > 0.1 or player.jumpHeight > 0.08
    )
    geo.animate(player, dt, airborne, height_speed)
    shadow = getattr(player.group.userData, "shadow", None)
    if shadow:
        shadow.position.y = -player.jumpHeight + 0.012
        shadow.scale.setScalar(max(0.55, 1 - player.jumpHeight * 0.18))
