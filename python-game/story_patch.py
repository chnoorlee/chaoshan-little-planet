"""Replace the story methods in the supplied Game Jam build in memory."""

# 这里只替换剧情方法，让场景通过接口取得任务。判断该找谁、能做什么，请看 story.py 的 plan。
def patch(source: str) -> str:
    try:
        start = source.index("dz=class{world;residents;gang;progress;host;")
        end = source.index("}restart(){this.progress.restart()}", start)
    except ValueError as error:
        raise ValueError("Unexpected story class in the supplied game") from error

    fragment = source[start:end]
    replacements = (
        ("get phase(){", "get busyNow(){",
         "get phase(){return storyPort.plan(this).phase}"),
        ("get stationsDone(){", "get recruited(){",
         "get stationsDone(){return storyPort.plan(this).stationsDone}"),
        ("get dayTarget(){", "r(e){return this.residents.get(e)}",
         "get dayTarget(){return storyPort.plan(this).dayTarget}"),
        ("objective(e){", "residentAction(e){", """
            objective(player){return storyPort.objective(this,player)}
            journal(){return storyPort.journal(this)}
            hasNews(id){return storyPort.hasNews(this,id)}
            actions(player){return storyPort.actions(this,player)}
        """),
        ("callAyan(){", "playCards(){", 'callAyan(){storyPort.invite(this,"ayan")}'),
        ("callAhai(){", "pickGoose(){", 'callAhai(){storyPort.invite(this,"ahai")}'),
        ("callAjuan(){", "playBand(){", 'callAjuan(){storyPort.invite(this,"ajuan")}'),
        ("callArui(){", "stackUp(){", 'callArui(){storyPort.invite(this,"arui")}'),
        ("essay(){", "freeShout(e){", "essay(){return storyPort.essay(this)}"),
        ("i===`calls`&&!this.busy&&(this.callTimer-=e", "}release(){",
         'if(i==="calls")PY.story.update_calls(this,e)'),
    )
    for left, right, replacement in replacements:
        if fragment.count(left) != 1 or fragment.count(right) != 1:
            raise ValueError(f"Unexpected story method near {left}")
        begin = fragment.index(left)
        finish = fragment.index(right, begin)
        fragment = fragment[:begin] + replacement + fragment[finish:]
    return source[:start] + fragment + source[end:]
