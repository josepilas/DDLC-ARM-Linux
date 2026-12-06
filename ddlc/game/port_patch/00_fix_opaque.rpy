init -999 python:
    R = renpy.Render
    def P(w, h, *a, **k):
        k.pop("opaque", 0)
        return R(w, h, *a, **k)
    renpy.Render = P
