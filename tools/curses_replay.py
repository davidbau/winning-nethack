"""pyte with the one control sequence curses programs rely on and pyte leaves out: REP (CSI n b).

ncurses repeats a character with CSI n b ('rep' in terminfo) when a run is long: window borders and
runs of blanks.  pyte ignores it, so long borders collapse to a corner pair and blanks never overwrite
old text.  RScreen remembers the last character drawn and RByteStream routes CSI b to repeat_last.
"""
import pyte


class RScreen(pyte.Screen):
    _last = ' '

    def draw(self, data):
        if data:
            self._last = data[-1]
        super().draw(data)

    def repeat_last(self, count=1, *args):
        n = max(1, min(int(count or 1), 500))
        pyte.Screen.draw(self, self._last * n)


class RByteStream(pyte.ByteStream):
    csi = dict(pyte.ByteStream.csi, b='repeat_last')


def make(cols, rows):
    scr = RScreen(cols, rows)
    st = RByteStream(scr)
    st.use_utf8 = False
    return scr, st
