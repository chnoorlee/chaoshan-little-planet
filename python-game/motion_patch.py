"""Bind this particular Game Jam build's character classes to motion.py."""
# 下方字符串是交给浏览器的脚本。它把角色和按键传给 Python，具体怎么算移动请看 motion.py。
_PLAYER_METHODS = """
reset(point) { PY.motion.reset_player(this, point, undefined, motionGeometry); }
restorePose(point, heading) {
    PY.motion.reset_player(this, point, heading, motionGeometry);
}
update(dt, keys, view) { PY.motion.move(this, dt, keys, view, motionGeometry); }
"""

# 找到原脚本中负责移动的代码段，换成上面的调用，返回拼好的脚本文本。
def patch(source: str) -> str:
    """Keep constructors, scene objects and mesh collision queries intact."""
    try:
        physics = source.index("cN=class{collision;height;")
        start = source.index("get interpolationAlpha(){", physics)
        player = source.index("},lN=class{world;group;", start)
        reset = source.index("reset(e){this.normal.copy(e).normalize()", player)
        end = source.index("},uN=.35,dN=.18,fN=.5", reset)
    except ValueError as error:
        raise ValueError("Unexpected character controller in the supplied game") from error
    # 物理对象保留场景数据。角色的三个入口直接在 Python 中推进物理和同步模型。
    return source[:start] + source[player:reset] + _PLAYER_METHODS + source[end:]
