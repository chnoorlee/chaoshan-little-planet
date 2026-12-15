"""Navigation, game clock and snake-like yingge troupe on the sphere."""
from math import exp, acos, atan2, ceil


def hour_after_ending(previous, dt, finished, title):
    if not finished or title:
        return None
    return ((previous if previous is not None else 21) + dt / 35) % 24


def smoothstep(start, end, value):
    x = min(1, max(0, (value - start) / (end - start)))
    return x * x * (3 - 2 * x)


def darkness(hour):
    return max(1 - smoothstep(5.3, 6.7, hour), smoothstep(18.5, 20, hour))


def choose_action(actions, player):
    """Lower cost wins. A tie preserves the original order of NPCs."""
    def cost(action):
        penalty = .5 if getattr(action, "disabled", False) else 0
        return action.position.distanceTo(player) + penalty - (getattr(action, "priority", 0) or 0)
    return min(actions, key=cost, default=None)


def navigate(ui, objective, player, forward, radius):
    # Distance is an arc on the sphere. Heading is in the camera's tangent plane.
    target, normal = objective.target, player.normal
    offset = target.clone().sub(player.position).projectOnPlane(normal).normalize()
    right = forward.clone().cross(normal).normalize()
    heading = atan2(offset.dot(right), offset.dot(forward))
    cosine = normal.dot(target.clone().normalize())
    distance = acos(min(1, max(-1, cosine))) * radius
    ui.setDestination(objective.targetName, distance, heading)


SPACING = .82
STEP = .1
HISTORY = 1200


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


def push(team, position, normal):
    trail = team.trail
    distance = 0
    if len(trail):
        previous = trail[len(trail) - 1]
        distance = previous.d + previous.p.distanceTo(position)
    team.addPoint(position.clone(), normal.clone(), distance)
    team.total = distance
    if len(trail) > HISTORY:
        trail.splice(0, len(trail) - HISTORY)


def record(team, position, normal):
    trail = team.trail
    if not len(trail) or trail[len(trail) - 1].p.distanceTo(position) >= STEP:
        push(team, position, normal)


def sample(team, back, position, normal):
    """Find a point by distance along the trail, independent of frame rate."""
    trail = team.trail
    if not len(trail):
        return
    distance = team.total - back
    if distance <= trail[0].d:
        position.copy(trail[0].p)
        normal.copy(trail[0].n)
        return
    low, high = 0, len(trail) - 1
    while high - low > 1:
        mid = (low + high) // 2
        if trail[mid].d < distance:
            low = mid
        else:
            high = mid
    start, end = trail[low], trail[high]
    weight = (distance - start.d) / (end.d - start.d) if end.d > start.d else 0
    position.lerpVectors(start.p, end.p, weight)
    normal.lerpVectors(start.n, end.n, weight).normalize()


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
        sample(team, 1 + index * SPACING, point, team.scratchN)
        delta = point.clone().sub(member.pos)
        distance = delta.length()
        if member.joining and distance < .5:
            member.joining = False
        limit = 5.8 if member.joining or distance > 2.5 else 2.6
        walked = 0
        if distance > .03:
            speed = min(limit, distance * (3 if member.joining else 5))
            member.speed += (speed - member.speed) * (1 - exp(-dt * 8))
            walked = min(distance, member.speed * dt)
            member.pos.addScaledVector(delta.normalize(), walked)
            if distance > .05:
                member.forward.copy(tangent(member.pos.clone().normalize(), delta))
        else:
            member.speed *= exp(-dt * 10)
        if distance > 12:
            member.pos.copy(point)
        normal = member.pos.clone().normalize()
        member.normal.copy(normal)
        member.pos.copy(normal).multiplyScalar(terrain(normal, member.pos.length()))
        npc.drive(member.pos, member.normal, member.forward, walked / max(dt, .0001))
