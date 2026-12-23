def snap_turns(current, target, increment=30):
    if increment<=0 or 360%increment:raise ValueError("increment must divide 360")
    current%=360;target%=360
    delta=(target-current+540)%360-180
    steps=round(delta/increment)
    if (current+steps*increment)%360!=target:raise ValueError("target not aligned")
    return [increment if steps>0 else -increment]*abs(steps)
