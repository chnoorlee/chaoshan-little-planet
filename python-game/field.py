"""Navigation, game clock and snake-like yingge troupe on the sphere."""
from math import exp, acos, atan2, ceil

# 结局后才让时间自己走。累计 35 秒游戏时间，时钟前进 1 小时，过了 24 点就从 0 算起。
def hour_after_ending(previous, dt, finished, title):
    if not finished or title:
        return None  # 返回 None 表示这次不接管时钟。
    return ((previous if previous is not None else 21) + dt / 35) % 24


def smoothstep(start, end, value):
    x = min(1, max(0, (value - start) / (end - start)))
    return x * x * (3 - 2 * x)

# 0 表示天亮，1 表示天黑。日出和日落时让亮度逐渐变化。
def darkness(hour):
    return max(1 - smoothstep(5.3, 6.7, hour), smoothstep(18.5, 20, hour))

# 附近同时能做几件事时，选分数最低的那一项。距离近、优先级高都更容易被选中。
def choose_action(actions, player):
    """Lower cost wins. A tie preserves the original order of NPCs."""
    def cost(action):
        penalty = .5 if getattr(action, "disabled", False) else 0  # 禁用项加 0.5 分，仍可能选中。
        return action.position.distanceTo(player) + penalty - (getattr(action, "priority", 0) or 0)
    return min(actions, key=cost, default=None)  # 候选列表为空才返回 None。


def navigate(ui, objective, player, forward, radius):
    # 先把目标方向投到脚下的平面，再以镜头朝向为正前方，算出箭头该转多少。
    target, normal = objective.target, player.normal
    offset = target.clone().sub(player.position).projectOnPlane(normal).normalize()
    right = forward.clone().cross(normal).normalize()
    heading = atan2(offset.dot(right), offset.dot(forward))
    cosine = normal.dot(target.clone().normalize())
    distance = acos(min(1, max(-1, cosine))) * radius  # 球面上的路程 = 圆心角 × 半径。
    ui.setDestination(objective.targetName, distance, heading)  # 只更新导航提示，玩家自己走过去。


SPACING = .82  # 相邻队员的目标点沿路线相隔 0.82 个单位。
STEP = .1  # 主角离上个记录点至少 0.1 个单位才记下一个点。
HISTORY = 1200  # 最多保留最近的 1200 个点。

# 刚开始还没有走过的路，先在主角身后补一段，让队员一开始就能排好。
def reset(team, position, normal, forward):
    team.trail.length = 0
    team.total = 0
    back = forward.clone().negate()
    radius = position.length()
    for index in range(ceil(7.56 / STEP), -1, -1):
        axis = normal.clone().multiplyScalar(radius).addScaledVector(back, index * STEP).normalize()
        push(team, axis.clone().multiplyScalar(radius), axis)
    for i, member in enumerate(team.members):
        sample(team, 1 + i * SPACING, member.pos, member.normal)
        member.resident.drive(member.pos, member.normal, forward, 0)

# 每个点存三个量。p 是位置，n 是脚下朝外的方向，d 是沿路线走到这里的累计路程。
def push(team, position, normal):
    trail = team.trail
    distance = 0
    if len(trail):
        previous = trail[len(trail) - 1]
        distance = previous.d + previous.p.distanceTo(position)  # 累计 3，再走 2，就记 5。
    team.addPoint(position.clone(), normal.clone(), distance)  # 复制坐标，避免主角一走，旧脚印也跟着变。
    team.total = distance
    if len(trail) > HISTORY:
        trail.splice(0, len(trail) - HISTORY)  # 删掉最早的点，剩下的累计路程不用重算。

# 每次调用先看距离。站着不动时，不会反复记录同一个点。
def record(team, position, normal):
    trail = team.trail
    if not len(trail) or trail[len(trail) - 1].p.distanceTo(position) >= STEP:
        push(team, position, normal)

# sample 把结果写进 position 和 normal。back 表示从最新记录点沿原路往回量多远。
def sample(team, back, position, normal):
    """Find a point by distance along the trail, independent of frame rate."""
    trail = team.trail
    if not len(trail):  # 没有轨迹就保留调用者原来的坐标。
        return
    distance = team.total - back  # 累计走了 10，队员落后 3，就要找累计路程为 7 的位置。
    if distance <= trail[0].d:  # 记录的路不够长，就用最早的点。
        position.copy(trail[0].p)
        normal.copy(trail[0].n)
        return
    low, high = 0, len(trail) - 1
    while high - low > 1:  # 路程按顺序排列，每次排除约一半，直到剩下相邻两点。
        mid = (low + high) // 2
        if trail[mid].d < distance:
            low = mid  # 中点还没走到目标，继续在右半段找。
        else:
            high = mid
    start, end = trail[low], trail[high]
    weight = (distance - start.d) / (end.d - start.d) if end.d > start.d else 0
    position.lerpVectors(start.p, end.p, weight)  # 例如 7 在 6 和 8 的正中间，权重就是 0.5。
    normal.lerpVectors(start.n, end.n, weight).normalize()  # 混合两个方向后重新把长度调到 1。

# 从这里看队员怎么拐弯。先用 sample 找他该去的地方，再算这帧能往那里走多远。
def follow(team, dt, terrain, tangent):
    for index, member in enumerate(team.members):
        npc = member.resident
        if not team.active:
            member.speed = 0
            member.pos.copy(npc.position)
            member.normal.copy(npc.normal)
            member.forward.copy(npc.forward)
            member.joining = True
            continue
        if npc.mode == "pose":
            npc.mode = "follow"
        point = team.scratch
        sample(team, 1 + index * SPACING, point, team.scratchN)  # 第一人落后 1，第二人落后 1.82。
        delta = point.clone().sub(member.pos)
        distance = delta.length()
        if member.joining and distance < .5:
            member.joining = False
        limit = 5.8 if member.joining or distance > 2.5 else 2.6
        walked = 0
        if distance > .03:
            speed = min(limit, distance * (3 if member.joining else 5))
            member.speed += (speed - member.speed) * (1 - exp(-dt * 8))
            walked = min(distance, member.speed * dt)  # 这一帧最多走到目标，避免走过头。
            member.pos.addScaledVector(delta.normalize(), walked)
            if distance > .05:
                member.forward.copy(tangent(member.pos.clone().normalize(), delta))
        else:
            member.speed *= exp(-dt * 10)
        if distance > 12:
            member.pos.copy(point)  # 落后太远时直接归队。
        normal = member.pos.clone().normalize()
        member.normal.copy(normal)
        member.pos.copy(normal).multiplyScalar(terrain(normal, member.pos.length()))  # 根据地形把脚放回地面。
        npc.drive(member.pos, member.normal, member.forward, walked / max(dt, .0001))
