init 999 python:
    def screenshot_srf():
        return renpy.display.pgrender.surface((config.screen_width, config.screen_height), True)

    renpy.screenshot = lambda *args, **kwargs: None

