"""Compare two trail lookups using the same recorded walk, without a browser."""
import argparse
from dataclasses import dataclass
import json
import math
from pathlib import Path

import field


DEFAULT_ROUTE = Path(__file__).resolve().parent / "samples" / "route.json"


@dataclass
class Vector:
    """The small part of the scene's vector interface that field.py needs."""
    xyz: tuple[float, ...] = (0.0, 0.0, 0.0)

    def clone(self):
        return Vector(self.xyz)

    def copy(self, other):
        self.xyz = other.xyz
        return self

    def distanceTo(self, other):
        return math.dist(self.xyz, other.xyz)

    def lerpVectors(self, a, b, weight):
        self.xyz = tuple(x + (y - x) * weight for x, y in zip(a.xyz, b.xyz))
        return self

    def normalize(self):
        length = math.hypot(*self.xyz) or 1
        self.xyz = tuple(x / length for x in self.xyz)
        return self


class Trail(list):
    """Adapt the browser array operation used at the history limit."""
    def splice(self, start, count):
        del self[start:start + count]


class Team:
    def __init__(self):
        self.trail = Trail()
        self.total = 0
        self.reads = 0

    def addPoint(self, position, normal, distance):
        self.trail.append(Point(position, normal, distance, self))


@dataclass
class Point:
    p: Vector
    n: Vector
    distance: float
    team: Team

    @property
    def d(self):
        self.team.reads += 1
        return self.distance


def linear_sample(team, back, position, normal):
    """Reference lookup with the same endpoint and interpolation rules."""
    trail = team.trail
    distance = team.total - back
    if distance <= trail[0].d:
        position.copy(trail[0].p)
        normal.copy(trail[0].n)
        return
    high = 1
    while high < len(trail) - 1 and trail[high].d < distance:
        high += 1
    start, end = trail[high - 1], trail[high]
    weight = (distance - start.d) / (end.d - start.d) if end.d > start.d else 0
    position.lerpVectors(start.p, end.p, weight)
    normal.lerpVectors(start.n, end.n, weight).normalize()


def load_route(path):
    frames = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(frames, list) or not frames:
        raise ValueError("expected a nonempty JSON array of [x, y, z] positions")
    for frame, row in enumerate(frames, 1):
        if (not isinstance(row, list) or len(row) != 3
                or not all(type(x) in (int, float) and abs(x) <= 1_000_000 for x in row)):
            raise ValueError(f"frame {frame}: expected three numbers within ±1000000")
    return [Vector(tuple(row)) for row in frames]


def compare(positions, members):
    """Replay each frame against one shared path, starting without a prefilled tail."""
    if not positions or members not in range(1, 7):
        raise ValueError("expected at least one position and 1 to 6 members")
    team = Team()
    linear_reads = binary_reads = 0
    max_error = 0.0
    for pos in positions:
        field.record(team, pos, pos.clone().normalize())
        targets = []
        for index in range(members):
            back = 1 + index * field.SPACING
            reference, actual = Vector(), Vector()
            team.reads = 0
            linear_sample(team, back, reference, Vector())
            linear_reads += team.reads
            team.reads = 0
            field.sample(team, back, actual, Vector())
            binary_reads += team.reads
            error = max(abs(a - b) for a, b in zip(reference.xyz, actual.xyz))
            max_error = max(max_error, error)
            targets.append(list(actual.xyz))
    return {
        "frames": len(positions), "members": members, "queries": len(positions) * members,
        "trail_points": len(team.trail), "linear_reads": linear_reads,
        "binary_reads": binary_reads, "max_position_error": max_error,
        "last_targets": targets,
    }


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--route", type=Path, default=DEFAULT_ROUTE)
    parser.add_argument("--members", type=int, choices=range(1, 7), default=6)
    parser.add_argument("--output", type=Path, help="also save the full JSON result")
    args = parser.parse_args(argv)
    try:
        if args.output and args.output.resolve() == args.route.resolve():
            parser.error("output must be different from the input route")
        result = compare(load_route(args.route), args.members)
        report = json.dumps(result, indent=2, allow_nan=False)
        if args.output:
            args.output.write_text(report + "\n", encoding="utf-8")
        print(report)
    except (ValueError, OSError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
