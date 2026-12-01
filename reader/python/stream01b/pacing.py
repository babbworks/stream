"""Paced opening: the kernel reads a log one trace event at a time, and only
moves on when the viewer asks for the next event. The animation leads.

Pacing changes timing only: the paced reader reaches exactly the state an
unpaced reader reaches (tested in tests/test_pacing.py).
"""
import copy
import queue
import threading

from .kernel import Reader, LogError


class _Pacer:
    def __init__(self):
        self.events = queue.Queue()
        self.permit = threading.Semaphore(0)
        self.first = True
        self.finished = False

    def emit(self, ev):
        self.events.put(ev)
        self.permit.acquire()

    def next_event(self, timeout=10):
        if self.finished and self.events.empty():
            return {"done": True}
        if not self.first:
            self.permit.release()
        self.first = False
        try:
            return self.events.get(timeout=timeout)
        except queue.Empty:
            return {"done": self.finished, "waiting": not self.finished}


class PacedReader(Reader):
    def __init__(self, pacer, **kw):
        self._pacer = pacer
        super().__init__(**kw)

    def _ev(self, event, **data):
        super()._ev(event, **data)
        if getattr(self, "_pacer", None) is not None:
            self._pacer.emit(dict(self.trace[-1]))

    def __deepcopy__(self, memo):
        clone = Reader.__new__(Reader)
        for k, v in self.__dict__.items():
            if k != "_pacer":
                setattr(clone, k, copy.deepcopy(v, memo))
        return clone


class PacedOpening:
    def __init__(self, log):
        self.log = log
        self.pacer = _Pacer()
        self.reader = None
        self.error = None

    def start(self):
        def run():
            try:
                self.reader = PacedReader(self.pacer, policy_resolver=self.log._policy,
                                          pack_resolver=self.log._pack)
                self.reader.open(self.log.lines())
            except LogError as e:
                self.error = str(e)
                self.pacer.events.put({"ev": "log.error", "pos": 0, "reason": str(e)})
            finally:
                self.pacer.finished = True
                self.pacer.events.put({"ev": "done", "pos": self.reader.n if self.reader else 0})
        threading.Thread(target=run, daemon=True).start()

    def next_event(self):
        return self.pacer.next_event()
